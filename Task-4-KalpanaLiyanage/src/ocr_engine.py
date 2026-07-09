import pytesseract
from pytesseract import Output


def _parse_confidence(value):
    try:
        return float(value)
    except ValueError:
        return -1.0


def _build_readable_text(words):
    if not words:
        return ""

    lines = {}
    for word in words:
        line_key = (word["block_num"], word["par_num"], word["line_num"])
        lines.setdefault(line_key, []).append(word)

    text_lines = []
    previous_block = None
    previous_paragraph = None

    for line_key in sorted(lines):
        block_num, par_num, _ = line_key

        if previous_block is not None and block_num != previous_block:
            text_lines.append("")
        elif previous_paragraph is not None and par_num != previous_paragraph:
            text_lines.append("")

        line_words = sorted(lines[line_key], key=lambda item: item["x"])
        text_lines.append(" ".join(word["text"] for word in line_words))

        previous_block = block_num
        previous_paragraph = par_num

    return "\n".join(text_lines).strip()


def run_ocr(processed_image, confidence_limit=80):
    try:
        data = pytesseract.image_to_data(
            processed_image,
            output_type=Output.DICT,
            config="--oem 3 --psm 6 -c preserve_interword_spaces=1",
        )
    except pytesseract.TesseractNotFoundError as error:
        raise RuntimeError(
            "Tesseract OCR Engine is not installed or not added to PATH."
        ) from error

    detected_words = []

    for index, raw_text in enumerate(data["text"]):
        text = raw_text.strip()
        confidence = _parse_confidence(data["conf"][index])

        if text and confidence >= confidence_limit:
            detected_words.append(
                {
                    "text": text,
                    "confidence": confidence,
                    "x": data["left"][index],
                    "y": data["top"][index],
                    "width": data["width"][index],
                    "height": data["height"][index],
                    "block_num": data["block_num"][index],
                    "par_num": data["par_num"][index],
                    "line_num": data["line_num"][index],
                }
            )

    extracted_text = _build_readable_text(detected_words)
    total_confidence = sum(word["confidence"] for word in detected_words)
    average_confidence = (
        total_confidence / len(detected_words) if detected_words else 0.0
    )

    return {
        "words": detected_words,
        "text": extracted_text,
        "word_count": len(detected_words),
        "character_count": len("".join(extracted_text.split())),
        "average_confidence": average_confidence,
    }

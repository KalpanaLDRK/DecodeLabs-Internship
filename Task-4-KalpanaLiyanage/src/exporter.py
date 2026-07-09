from pathlib import Path


def save_text(extracted_text, output_folder):
    output_path = Path(output_folder) / "extracted_text.txt"
    output_path.write_text(extracted_text, encoding="utf-8")
    return str(output_path)


def save_summary(image_details, quality_result, ocr_result, processing_time, output_folder):
    output_path = Path(output_folder) / "summary.txt"
    blur_score, quality_status = quality_result

    summary = f"""AI Smart Document Scanner & OCR System

Image Details
File Name     : {image_details['file_name']}
Width         : {image_details['width']} px
Height        : {image_details['height']} px
Image Size    : {image_details['image_size']}
Format        : {image_details['format']}
File Size     : {image_details['file_size_kb']} KB

Image Quality
Blur Score    : {blur_score}
Quality       : {quality_status}

OCR Statistics
Words Detected      : {ocr_result['word_count']}
Characters Detected : {ocr_result['character_count']}
Average Confidence  : {ocr_result['average_confidence']:.2f}%
Processing Time     : {processing_time:.2f} seconds

Extracted Text
{ocr_result['text']}
"""

    output_path.write_text(summary, encoding="utf-8")
    return str(output_path)

from pathlib import Path

import cv2


def draw_bounding_boxes(original_image, words, output_folder):
    highlighted_image = original_image.copy()

    for word in words:
        x = word["x"]
        y = word["y"]
        width = word["width"]
        height = word["height"]
        confidence = word["confidence"]
        if confidence >= 90:
            box_color = (0, 255, 0)
        else:
            box_color = (0, 165, 255)

        cv2.rectangle(
            highlighted_image,
            (x, y),
            (x + width, y + height),
            box_color,
            2,
        )

        label = f"{confidence:.0f}%"
        label_y = y - 8 if y - 8 > 10 else y + height + 18
        cv2.putText(
            highlighted_image,
            label,
            (x, label_y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            box_color,
            1,
            cv2.LINE_AA,
        )

    output_path = Path(output_folder) / "highlighted_image.jpg"
    cv2.imwrite(str(output_path), highlighted_image)
    return str(output_path)

from pathlib import Path

import cv2
from PIL import Image


SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif"}


def load_image(image_path):
    path_object = Path(image_path)

    if not path_object.exists():
        raise FileNotFoundError("Invalid image path. File does not exist.")

    if path_object.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError("Unsupported image file. Use JPG, PNG, BMP, or TIFF.")

    image = cv2.imread(str(path_object))
    if image is None:
        raise ValueError("The selected file could not be loaded as an image.")

    try:
        pil_image = Image.open(path_object)
    except Exception as error:
        raise ValueError("Unable to read image details with Pillow.") from error

    return image, pil_image, path_object


def get_image_details(path_object, image, pil_image):
    height, width = image.shape[:2]
    file_size_kb = path_object.stat().st_size / 1024

    return {
        "file_name": path_object.name,
        "width": width,
        "height": height,
        "image_size": f"{width} x {height}",
        "format": pil_image.format or path_object.suffix.replace(".", "").upper(),
        "file_size_kb": round(file_size_kb, 2),
    }


def check_image_quality(image):
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur_score = cv2.Laplacian(gray_image, cv2.CV_64F).var()

    if blur_score >= 100:
        quality_status = "Good"
    else:
        quality_status = "Low Quality"

    return round(blur_score, 2), quality_status


def preprocess_image(image):
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)
    threshold_image = cv2.adaptiveThreshold(
        blurred_image,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        11,
    )
    return threshold_image


def prepare_ocr_image(image):
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # A light contrast boost usually helps Tesseract more than a heavy threshold
    # on clean printed pages such as letters, invoices, and book pages.
    contrast_image = cv2.convertScaleAbs(gray_image, alpha=1.25, beta=10)

    sharpen_kernel = cv2.getGaussianKernel(3, 0)
    sharpen_kernel = sharpen_kernel @ sharpen_kernel.T
    blurred_image = cv2.filter2D(contrast_image, -1, sharpen_kernel)
    ocr_ready_image = cv2.addWeighted(contrast_image, 1.5, blurred_image, -0.5, 0)

    return ocr_ready_image


def save_processed_image(processed_image, output_folder):
    output_path = Path(output_folder) / "processed_image.jpg"
    cv2.imwrite(str(output_path), processed_image)
    return str(output_path)

import time

from colorama import Fore, Style, init

from src.exporter import save_summary, save_text
from src.image_processor import (
    check_image_quality,
    get_image_details,
    load_image,
    prepare_ocr_image,
    preprocess_image,
    save_processed_image,
)
from src.ocr_engine import run_ocr
from src.utils import (
    clear_screen,
    create_scan_folder,
    create_output_folder,
    pause,
    print_error,
    print_heading,
    print_info,
    print_success,
)
from src.visualizer import draw_bounding_boxes


OUTPUT_FOLDER = "output"
CONFIDENCE_LIMIT = 80


def show_welcome():
    clear_screen()
    print_heading("AI SMART DOCUMENT SCANNER & OCR SYSTEM")
    print("Extract text from document images using OpenCV and Tesseract OCR.")
    print("=" * 60)


def show_help():
    clear_screen()
    print_heading("HELP")
    print("1. Place a document image inside the images folder, or copy its full path.")
    print("2. Choose Scan Document from the menu.")
    print("3. Enter the image path when asked.")
    print("4. The program will preprocess the image, run OCR, and save results.")
    print()
    print("Supported image files: .jpg, .jpeg, .png, .bmp, .tiff")
    print("Required external software: Tesseract OCR Engine")
    print()
    print("Saved output files:")
    print("- output/scan_001/processed_image.jpg")
    print("- output/scan_001/highlighted_image.jpg")
    print("- output/scan_001/extracted_text.txt")
    print("- output/scan_001/summary.txt")
    pause()


def view_sample_images():
    clear_screen()
    print_heading("SAMPLE IMAGES")
    sample_folder = "images"

    try:
        from pathlib import Path

        image_files = [
            file_path
            for file_path in Path(sample_folder).iterdir()
            if file_path.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".tiff"}
        ]
    except FileNotFoundError:
        image_files = []

    if not image_files:
        print_error("No sample images found in the images folder.")
        print("Add document images to the images folder and scan them from the menu.")
    else:
        print_info("Available sample images:")
        for number, file_path in enumerate(image_files, start=1):
            print(f"{number}. {file_path}")

    pause()


def show_about():
    clear_screen()
    print_heading("ABOUT")
    print("Project Title : AI Smart Document Scanner & OCR System")
    print("Project Type  : Image or Text Recognition using available libraries")
    print("OCR Engine    : Tesseract OCR through pytesseract")
    print("Preprocessing : OpenCV grayscale, blur, and adaptive thresholding")
    print()
    print("This console application extracts text from document images, filters")
    print("low-confidence OCR results, draws bounding boxes, and saves each scan")
    print("inside its own output folder.")
    pause()


def print_image_details(details):
    print_info("Image Details:")
    print(f"File Name     : {details['file_name']}")
    print(f"Width         : {details['width']} px")
    print(f"Height        : {details['height']} px")
    print(f"Image Size    : {details['image_size']}")
    print(f"Format        : {details['format']}")
    print(f"File Size     : {details['file_size_kb']} KB")
    print()


def print_statistics(ocr_result, processing_time):
    print_info("OCR Statistics:")
    print(f"Words Detected      : {ocr_result['word_count']}")
    print(f"Characters Detected : {ocr_result['character_count']}")
    print(f"Average Confidence  : {ocr_result['average_confidence']:.2f}%")
    print(f"Processing Time     : {processing_time:.2f} seconds")
    print()


def print_image_quality(blur_score, quality_status):
    print_info("Image Quality:")
    print(f"Blur Score    : {blur_score}")
    print(f"Quality       : {quality_status}")
    if quality_status == "Low Quality":
        print_error("Image quality is low. OCR accuracy may decrease.")
    print()


def print_process_summary(ocr_result, processing_time, files_saved):
    print("=" * 30)
    print("PROCESS COMPLETED".center(30))
    print("=" * 30)
    print("Status              : SUCCESS")
    print(f"Words Detected      : {ocr_result['word_count']}")
    print(f"Characters Detected : {ocr_result['character_count']}")
    print(f"Average Confidence  : {ocr_result['average_confidence']:.2f}%")
    print(f"Processing Time     : {processing_time:.2f} seconds")
    print(f"Files Saved         : {files_saved}")
    print()


def scan_document():
    clear_screen()
    print_heading("SCAN DOCUMENT")

    image_path = input(Fore.CYAN + "Enter image path: " + Style.RESET_ALL).strip()
    image_path = image_path.strip('"')

    if not image_path:
        print_error("No image path entered.")
        pause()
        return

    try:
        start_time = time.time()
        original_image, pil_image, path_object = load_image(image_path)
        print_success("Image Loaded Successfully")
        print()

        details = get_image_details(path_object, original_image, pil_image)
        print_image_details(details)

        blur_score, quality_status = check_image_quality(original_image)
        print_image_quality(blur_score, quality_status)

        scan_folder = create_scan_folder(OUTPUT_FOLDER)

        print_info("Preprocessing:")
        processed_image = preprocess_image(original_image)
        ocr_ready_image = prepare_ocr_image(original_image)
        processed_path = save_processed_image(processed_image, scan_folder)
        print_success("Grayscale Conversion Completed")
        print_success("Gaussian Blur Completed")
        print_success("Adaptive Thresholding Completed")
        print()

        print(Fore.YELLOW + "Running OCR..." + Style.RESET_ALL)
        print()
        ocr_result = run_ocr(ocr_ready_image, confidence_limit=CONFIDENCE_LIMIT)

        if not ocr_result["words"]:
            print_error("No high-confidence text detected. Try a clearer image.")
            pause()
            return

        highlighted_path = draw_bounding_boxes(
            original_image,
            ocr_result["words"],
            scan_folder,
        )
        text_path = save_text(ocr_result["text"], scan_folder)

        processing_time = time.time() - start_time
        summary_path = save_summary(
            details,
            (blur_score, quality_status),
            ocr_result,
            processing_time,
            scan_folder,
        )

        print_info("Detected Text:")
        print(ocr_result["text"])
        print()

        print_statistics(ocr_result, processing_time)
        print_process_summary(ocr_result, processing_time, files_saved=4)

        print_info("Saved Files:")
        print(processed_path)
        print(highlighted_path)
        print(text_path)
        print(summary_path)
        print()

    except FileNotFoundError as error:
        print_error(str(error))
    except ValueError as error:
        print_error(str(error))
    except RuntimeError as error:
        print_error(str(error))
    except Exception as error:
        print_error(f"Unexpected error: {error}")

    pause()


def main():
    init(autoreset=True)
    create_output_folder(OUTPUT_FOLDER)

    while True:
        show_welcome()
        print("1. Scan Document")
        print("2. View Sample Images")
        print("3. Help")
        print("4. About")
        print("5. Exit")
        print()

        choice = input(Fore.CYAN + "Choose an option: " + Style.RESET_ALL).strip()

        if choice == "1":
            scan_document()
        elif choice == "2":
            view_sample_images()
        elif choice == "3":
            show_help()
        elif choice == "4":
            show_about()
        elif choice == "5":
            print_success("Thank you for using the OCR system.")
            break
        else:
            print_error("Invalid choice. Please select 1, 2, 3, 4, or 5.")
            pause()


if __name__ == "__main__":
    main()

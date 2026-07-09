# AI Smart Document Scanner & OCR System

## Project Description

AI Smart Document Scanner & OCR System is a console-based Python application that extracts readable text from document images using Optical Character Recognition (OCR). The project utilizes OpenCV for image preprocessing and Tesseract OCR (via pytesseract) to recognize and extract machine-readable text.

This project was developed as **Project 4** for the **DecodeLabs Artificial Intelligence Internship** and fulfills the requirement of implementing **Image or Text Recognition using available AI libraries**.

---

## Features

- Console-based menu-driven application
- Scan document images using OCR
- View available sample images
- Help and About sections
- Image validation and file information display
- Image quality assessment using Laplacian blur detection
- Image preprocessing using:
  - Grayscale conversion
  - Gaussian Blur
  - Adaptive Thresholding
- OCR using Tesseract (pytesseract)
- Text reconstruction using block, paragraph, and line information
- Confidence-based filtering (minimum confidence: 80%)
- Bounding box visualization
- Green bounding boxes for confidence ≥ 90%
- Orange bounding boxes for confidence between 80%–89%
- Separate output folder for every scan
- Export extracted text and scan summary
- Processing statistics
- Error handling for invalid files, unsupported formats, missing OCR engine, and images with no detected text

---

## Technologies Used

- Python
- OpenCV
- pytesseract
- Tesseract OCR Engine
- Pillow
- NumPy
- Colorama

---

## Project Structure

```text
Task-4-KalpanaLiyanage/
│
├── images/
│   ├── sample_business_letter.jpg
│   ├── sample_invoice.jpg
│   └── sample_receipt.jpg
│
├── output/
│   ├── scan_001/
│   ├── scan_002/
│   └── ...
│
├── src/
│   ├── __init__.py
│   ├── image_processor.py
│   ├── ocr_engine.py
│   ├── visualizer.py
│   ├── exporter.py
│   └── utils.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd Task-4-KalpanaLiyanage
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

---

## Install Tesseract OCR

### Windows

1. Download the Windows installer from:

https://github.com/UB-Mannheim/tesseract/wiki

2. Install Tesseract.

3. If necessary, add the installation folder to your Windows PATH.

Typical installation location:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

If your program cannot locate Tesseract automatically, specify the executable path inside `ocr_engine.py`:

```python
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
```

---

### macOS

```bash
brew install tesseract
```

### Linux

```bash
sudo apt install tesseract-ocr
```

---

## How to Run

Open a terminal inside the project folder.

Run:

```bash
python main.py
```

Main Menu:

```text
1. Scan Document
2. View Sample Images
3. Help
4. About
5. Exit
```

To scan a document, choose **Option 1** and enter an image path.

Examples:

```text
images/sample_invoice.jpg
```

```text
images/sample_business_letter.jpg
```

```text
images/sample_receipt.jpg
```

---

## Project Workflow

```text
Document Image
        │
        ▼
Load Image
        │
        ▼
Image Validation
        │
        ▼
Image Quality Check
        │
        ▼
Image Preprocessing
(Grayscale + Gaussian Blur + Adaptive Threshold)
        │
        ▼
Tesseract OCR
        │
        ▼
Confidence Filtering
        │
        ▼
Bounding Box Visualization
        │
        ▼
Export Results
```

---

## Sample Output

```text
============================================================
AI SMART DOCUMENT SCANNER & OCR SYSTEM
============================================================

Image Loaded Successfully

Image Details:
File Name     : sample_invoice.jpg
Width         : 750 px
Height        : 750 px
Format        : JPEG

Image Quality:
Blur Score    : 2505.25
Quality       : Good

Preprocessing:
[OK] Grayscale Conversion Completed
[OK] Gaussian Blur Completed
[OK] Adaptive Thresholding Completed

Running OCR...

Detected Text:
INVOICE
Payment Info
Signature

OCR Statistics:
Words Detected      : 10
Characters Detected : 44
Average Confidence  : 90.80%
Processing Time     : 0.94 seconds
```

---

## Output Files

Every scan is automatically saved in a unique folder.

```text
output/
│
├── scan_001/
│   ├── processed_image.jpg
│   ├── highlighted_image.jpg
│   ├── extracted_text.txt
│   └── summary.txt
│
├── scan_002/
│
└── scan_003/
```

This prevents previous scan results from being overwritten.

---

## Sample Documents Included

The project includes sample images for testing OCR on different document types.

- Invoice
- Business Letter
- Receipt

These samples demonstrate OCR performance on common real-world documents.

---

## Skills Demonstrated

- Python Programming
- Computer Vision
- Image Processing
- Optical Character Recognition (OCR)
- OpenCV
- Tesseract OCR Integration
- Image Quality Assessment
- Confidence-Based Filtering
- File Handling
- Modular Programming
- Error Handling
- Console Application Development

---

## Future Improvements

Potential enhancements include:

- Support for PDF documents
- Multi-language OCR
- Automatic document orientation correction
- OCR result export to PDF
- Graphical User Interface (GUI)
- Batch image processing
- Adjustable confidence threshold

---

## Notes

- OCR accuracy depends on image quality.
- Clear, high-resolution document images provide the best results.
- Blurry, low-resolution, or poorly lit images may reduce recognition accuracy.
- Tesseract OCR Engine must be installed separately because `pytesseract` is only a Python wrapper.

---

## Internship Information

**Program:** DecodeLabs Artificial Intelligence Internship

**Project:** Project 4 – Image or Text Recognition (Basic)

This project demonstrates the use of a pre-trained OCR model to extract machine-readable text from document images through image preprocessing, confidence-based filtering, and visual result annotation.

---

## License

This project was developed for educational purposes as part of the DecodeLabs Artificial Intelligence Internship.
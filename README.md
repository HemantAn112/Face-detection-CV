# Face Detection & Counting using OpenCV

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Haar%20Cascade-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Computer Vision](https://img.shields.io/badge/Domain-Computer%20Vision-00A86B?style=for-the-badge)

A clean, lightweight Computer Vision project built with **Python** and **OpenCV** that detects frontal human faces in photographs using a pretrained **Haar Cascade Classifier**, draws green bounding boxes around each detected face, counts the total faces, saves the annotated output, and displays the original vs. processed images side-by-side.

> 📄 Looking for the full academic report and function-by-function breakdown? Check out [CV_Mini_Project/README.md](CV_Mini_Project/README.md).

---

## ✨ Features

- **Frontal Face Detection** using OpenCV's pretrained `haarcascade_frontalface_default.xml` (with automatic local XML fallback).
- **Automated Face Counting** printed directly to the terminal (`Faces detected: N`).
- **Bounding Box Annotation** with crisp green (`#00FF00`, 2px) rectangles around every detected face.
- **CLI Argument Support** for running on custom input and output image paths (or using default `input.jpg` → `output.jpg`).
- **Side-by-Side GUI Comparison** displaying both **Original Image** and **Face Detection** windows cleanly positioned on screen.

---

## 🖼️ Sample Results

### Test Case 1 — Single Face (`input_1.jpg`)
- **Result:** `1` face detected accurately with zero false positives.

| Input | Output | Execution Screenshot |
| :---: | :---: | :---: |
| ![Input 1](CV_Mini_Project/input_1.jpg) | ![Output 1](CV_Mini_Project/output_1.jpg) | ![Screenshot 1](CV_Mini_Project/screenshot_1.png) |

### Test Case 2 — Multiple Faces (`input_2.jpg`)
- **Result:** `4` bounding boxes detected (`3` true frontal faces + `1` false positive around the high-contrast spacesuit mission emblem/folds).

| Input | Output | Execution Screenshot |
| :---: | :---: | :---: |
| ![Input 2](CV_Mini_Project/input_2.jpg) | ![Output 2](CV_Mini_Project/output_2.jpg) | ![Screenshot 2](CV_Mini_Project/screenshot_2.png) |

---

## ⚙️ How It Works

```text
Input Image ──▶ Grayscale Conversion ──▶ Haar Cascade Classifier ──▶ Green Bounding Boxes ──▶ Count, Save & Display
(BGR Image)     (cv2.COLOR_BGR2GRAY)      detectMultiScale(1.1, 5)    (0, 255, 0), 2px       len(faces) + imshow()
```

1. **Image Acquisition:** Reads the target image via `cv2.imread()`.
2. **Grayscale Conversion:** Converts BGR to single-channel grayscale with `cv2.cvtColor()` for faster Haar feature evaluation.
3. **Model Loading:** Loads `haarcascade_frontalface_default.xml` from `cv2.data.haarcascades` (falling back to the local XML file if needed).
4. **Multi-Scale Detection:** Scans the image pyramid with `detector.detectMultiScale(gray, 1.1, 5)` (`scaleFactor=1.1`, `minNeighbors=5`).
5. **Annotation & Output:** Draws rectangles via `cv2.rectangle()`, prints `len(faces)`, writes the output image to disk, and shows both windows via `cv2.imshow()`.

---

## 📁 Project Structure

```text
Face-detection-CV/
├── README.md                                  # Repository overview (this file)
└── CV_Mini_Project/
    ├── face_detection.py                      # Main Python script
    ├── haarcascade_frontalface_default.xml    # Pretrained Haar Cascade XML model
    ├── requirements.txt                       # Python dependencies (opencv-python)
    ├── README.md                              # Detailed project manual & academic report
    ├── input.jpg                              # Default input image
    ├── input_1.jpg                            # Test Case 1 input (single face)
    ├── input_2.jpg                            # Test Case 2 input (multiple faces)
    ├── output.jpg                             # Default output image
    ├── face_output.jpg                        # Secondary output generated for default run
    ├── output_1.jpg                           # Test Case 1 annotated output
    ├── output_2.jpg                           # Test Case 2 annotated output
    ├── screenshot_1.png                       # Execution screenshot (Test Case 1)
    └── screenshot_2.png                       # Execution screenshot (Test Case 2)
```

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/HemantAn112/Face-detection-CV.git
cd Face-detection-CV/CV_Mini_Project
```

### 2. Install Dependencies
```bash
python -m pip install -r requirements.txt
```
*(Or install directly via `python -m pip install opencv-python`.)*

### 3. Run the Script

**Default run** (reads `input.jpg`, saves `output.jpg` and `face_output.jpg`):
```bash
python face_detection.py
```

**Custom input/output paths:**
```bash
python face_detection.py input_1.jpg output_1.jpg
python face_detection.py input_2.jpg output_2.jpg
```

Press any key on the OpenCV image window to close the display windows and exit cleanly.

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Library:** OpenCV (`opencv-python`)
- **Classifier:** Pretrained Viola–Jones Haar Cascade (`haarcascade_frontalface_default.xml`)

---

## ⚠️ Known Limitations

Because Haar Cascades rely on rectangular contrast gradients rather than deep semantic features:
- **Pose Sensitivity:** Works best on frontal faces; side profiles or heavy tilts may be missed.
- **Lighting & Shadows:** Strong glare or deep shadows can lower detection accuracy.
- **Texture False Positives:** High-contrast patterns (such as badges or fabric folds, as seen in Test Case 2) can occasionally resemble facial contrast features.

---

## 👤 Author

**Hemant** — BCA Semester V (Computer Vision Mini Project)  
GitHub: [@HemantAn112](https://github.com/HemantAn112)

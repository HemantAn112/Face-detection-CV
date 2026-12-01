# Computer Vision Mini Project: Face Detection and Counting

**Course:** BCA Semester V (Sections 5A and 5B)  
**Project Selection:** Project A — Face Detection and Counting (Unit V)  
**Submission Deadline:** 30 November 2026  

---

### Student Information
- **Name:** Hemant
- **Roll Number:** [Roll Number]
- **Section:** [Section - 5A / 5B]

---

## 1. Project Aim

The aim of this project is to detect frontal human faces in a 2D digital photograph, draw green bounding boxes around all detected faces, and count and print the total number of detected faces using Python and OpenCV's pretrained Haar Cascade Classifier. 

> **Note:** Face detection identifies the presence and spatial bounding coordinates of human faces in an image; it does not recognize identities.

---

## 2. Working Methodology

The pipeline follows a sequential image processing workflow:

```
+---------------+     +-----------------------+     +--------------------------+     +-----------------------+     +-------------------+
|  Input Image  | --> | Grayscale Conversion  | --> | Haar Cascade Classifier  | --> | Draw Green Rectangles | --> | Count & Save/Show |
|  (input.jpg)  |     |  (cv2.COLOR_BGR2GRAY) |     |   (detectMultiScale)     |     |   ((0, 255, 0), 2px)  |     |   (len(faces))    |
+---------------+     +-----------------------+     +--------------------------+     +-----------------------+     +-------------------+
```

1. **Image Acquisition:** Read the source photograph (`input.jpg`, `input_1.jpg`, or `input_2.jpg`) into a multi-channel BGR matrix using OpenCV.
2. **Grayscale Preprocessing:** Convert the color image from BGR to single-channel 8-bit grayscale using `cv2.cvtColor()`. Grayscale conversion removes redundant chromaticity information and focuses purely on luminance patterns, speeding up feature evaluation significantly.
3. **Haar Cascade Loading:** Load OpenCV's pretrained frontal face model XML file (`haarcascade_frontalface_default.xml`) using `cv2.CascadeClassifier()`.
4. **Multi-Scale Detection:** Execute `detector.detectMultiScale()` over the grayscale image pyramid to evaluate Haar-like rectangular contrast features across different scales.
5. **Bounding Box Annotation:** Iterate through the detected face coordinates `(x, y, w, h)` and draw green rectangular overlays on the color image using `cv2.rectangle()`.
6. **Face Counting:** Count the detected bounding boxes via `len(faces)` and print the result in the terminal.
7. **Image Output & Interactive Display:** Write the annotated image to disk using `cv2.imwrite()` and present the original and processed images side-by-side using `cv2.imshow()`, awaiting user keyboard input via `cv2.waitKey(0)`.

---

## 3. Libraries and Technology Used

- **Python (v3.x / v3.14 compatible)**: Core programming language.
- **OpenCV (`opencv-python`)**: Computer vision library used for image input/output, color space conversion, cascade classification, drawing routines, and graphical window display.
- **Pretrained Model**: `haarcascade_frontalface_default.xml` (Paul Viola and Michael Jones algorithm implementation bundled with OpenCV).
- **No Machine Learning Model Training Required**: Pretrained statistical cascade weights are utilized directly.

---

## 4. Software Setup and Installation Instructions (Windows)

1. **Verify Python Installation:**
   Open a terminal (Command Prompt, PowerShell, or VS Code Terminal) and check your Python version:
   ```bash
   python --version
   ```
   *(If `python` is not recognized, use `py` instead).*

2. **Navigate to the Project Folder:**
   ```bash
   cd CV_Mini_Project
   ```

3. **Install OpenCV Dependency:**
   Install the required `opencv-python` package via pip:
   ```bash
   python -m pip install opencv-python
   ```
   Or install directly from `requirements.txt`:
   ```bash
   python -m pip install -r requirements.txt
   ```

---

## 5. Execution Commands

### Default Execution
To run the default example on `input.jpg`:
```bash
python face_detection.py
```
The program will:
1. Load `input.jpg`.
2. Process the image and print the detected face count to the console.
3. Save the resulting image as `output.jpg` (and `face_output.jpg`).
4. Display two side-by-side interactive GUI windows: **"Original Image"** and **"Face Detection"**.
5. Close the windows and terminate cleanly when any key is pressed.

### Running Specific Test Cases
You can also run specific test cases directly by providing custom input and output filenames as command-line arguments:

- **Test Case 1 (Single Face):**
  ```bash
  python face_detection.py input_1.jpg output_1.jpg
  ```

- **Test Case 2 (Multiple Faces):**
  ```bash
  python face_detection.py input_2.jpg output_2.jpg
  ```

*(Alternatively, copy `input_1.jpg` or `input_2.jpg` to `input.jpg` and execute `python face_detection.py` as described in Section 11 of the project manual).*

---

## 6. Explanation of Important OpenCV Functions

| OpenCV Function | Purpose and Description |
| :--- | :--- |
| `import cv2` | Imports the OpenCV Python bindings into the script namespace. |
| `cv2.imread(filename)` | Reads and decodes an image file into an `ndarray` in BGR color space. Returns `None` if the file does not exist or is corrupted. |
| `cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)` | Converts a 3-channel BGR image into a 1-channel grayscale image for feature extraction. |
| `cv2.data.haarcascades` | System path string pointing to OpenCV's built-in directory containing pretrained cascade XML models. |
| `cv2.CascadeClassifier(path)` | Instantiates and loads the Haar Cascade model XML file into memory for detection. |
| `detector.detectMultiScale(gray, 1.1, 5)` | Scans the grayscale image at multiple scales: <br>• `scaleFactor=1.1`: Decreases image scale by 10% per pyramid level.<br>• `minNeighbors=5`: Sets the minimum number of neighboring candidate rectangles required to retain a detection, suppressing false positives. |
| `cv2.rectangle(img, pt1, pt2, color, thickness)` | Draws a rectangle on the target image from top-left `(x, y)` to bottom-right `(x+w, y+h)`. `(0, 255, 0)` sets the color to green (BGR order), with a border thickness of `2` pixels. |
| `len(faces)` | Returns the total count of detected face bounding boxes. |
| `cv2.imwrite(filename, img)` | Encodes and writes the annotated image array to disk. |
| `cv2.imshow(winname, img)` | Opens a desktop GUI window displaying the image. |
| `cv2.moveWindow(winname, x, y)` | Sets the position of the window on the desktop screen. |
| `cv2.waitKey(0)` | Halts execution until a key is pressed in an active OpenCV window (`0` waits indefinitely). |
| `cv2.destroyAllWindows()` | Closes all opened OpenCV HighGUI display windows and frees system resources. |

---

## 7. Test Cases, Results, and Discussion

The project was evaluated on two distinct photographs: a single-face portrait and a multi-person group photograph.

### Test Case 1: Single Face Photograph
- **Input Image:** `input_1.jpg` (NASA Astronaut Eileen Collins, public domain, 512x512)
- **Faces Detected:** **1**
- **Output Image:** `output_1.jpg`
- **Screenshot:** `screenshot_1.png`

![Sample output](screenshot_1.png)

#### Observation:
The detector identified the frontal face with high spatial accuracy. The bounding box tightly encapsulates the facial boundary (forehead to chin, cheek to cheek) without any false positives in the background.

---

### Test Case 2: Multiple Face Photograph
- **Input Image:** `input_2.jpg` (Apollo 11 Crew Official Portrait: Neil Armstrong, Michael Collins, Buzz Aldrin, NASA public domain, 640x502)
- **Faces Detected:** **4**
- **Output Image:** `output_2.jpg`
- **Screenshot:** `screenshot_2.png`

![Sample output](screenshot_2.png)

#### Analysis of Results and Counting Errors:
- **Ground Truth Faces:** 3 frontal astronaut faces.
- **Detections Produced:** 4 bounding boxes.
- **Explanation of Counting Discrepancy:**
  - All **3 true astronaut faces** (Neil Armstrong on the left, Michael Collins in the top-center, and Buzz Aldrin on the right) were successfully detected with green bounding boxes.
  - **1 false positive detection** occurred on the lower-center portion of the spacesuit (around the NASA mission emblem patch and suit fabric creases).
  - **Reason for False Positive:** Haar Cascade classifiers evaluate contrast gradients between adjacent rectangular regions (Haar-like features: edge features, line features, four-rectangle features). The high-contrast circular mission emblem, combined with harsh frontal lighting and shadows in the fabric folds, mimicked the dark-light-dark intensity distribution typical of human eyes and the nose bridge, satisfying the cascade threshold at scale factor 1.1 and minNeighbors 5.

---

## 8. Limitations of Haar Cascade Classifiers

While Haar Cascade classifiers are lightweight, computationally efficient, and do not require heavy GPU hardware, they have inherent technical limitations:
1. **Pose Sensitivity:** Highly optimized for frontal faces; profile (side) views or tilted faces are frequently missed.
2. **Lighting and Shadows:** Uneven lighting, specular glare, or deep facial shadows can obscure characteristic contrast ratios, leading to missed detections.
3. **Texture Artifacts:** High-contrast fabric patterns, badges, buttons, or background clutter with dark-light horizontal/vertical patterns can trigger false alarms.
4. **Scale and Resolution Constraints:** Faces that are extremely small or distant from the camera may fall below the minimum window size.

---

## 9. Folder Structure

```
CV_Mini_Project/
├── face_detection.py                  # Main Python source script
├── README.md                          # Project documentation and manual report
├── requirements.txt                   # Dependency file (opencv-python)
├── haarcascade_frontalface_default.xml # Pretrained Haar Cascade XML model
├── input.jpg                          # Default runnable input image
├── input_1.jpg                        # Test Case 1 input photograph (Single face)
├── input_2.jpg                        # Test Case 2 input photograph (Multiple faces)
├── output.jpg                         # Default output image
├── output_1.jpg                       # Test Case 1 processed output image
├── output_2.jpg                       # Test Case 2 processed output image
├── screenshot_1.png                   # Actual execution screenshot of Test Case 1
└── screenshot_2.png                   # Actual execution screenshot of Test Case 2
```

---

## 10. Conclusion

The Face Detection and Counting project was successfully implemented following the BCA Semester V Computer Vision Mini Project guidelines. The program fulfills all functional and structural requirements: it converts input images to grayscale, applies OpenCV's pretrained Haar Cascade classifier, draws green bounding boxes, displays and prints face counts, saves output images, and provides interactive dual-window visualization.

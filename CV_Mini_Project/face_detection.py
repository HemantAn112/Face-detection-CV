"""
Computer Vision Mini Project
Project: Face Detection and Counting using OpenCV
Student Name: Hemant

Description:
This program detects frontal human faces in an input photograph using
OpenCV's pretrained Haar Cascade Classifier, draws green bounding boxes
around detected faces, prints the total face count, and saves/displays the result.
"""

import sys
import cv2


def main():
    # 1. Define file paths (default is input.jpg, can also take command line arguments)
    input_path = sys.argv[1] if len(sys.argv) > 1 else "input.jpg"
    output_path = sys.argv[2] if len(sys.argv) > 2 else "output.jpg"

    print("=" * 50)
    print("   FACE DETECTION AND COUNTING USING OPENCV")
    print("=" * 50)
    print(f"Loading image from: {input_path}")

    # Load the input image
    img = cv2.imread(input_path)

    # Handle missing or invalid image files
    if img is None:
        raise SystemExit(f"Cannot open {input_path}. Please check the file path.")

    # Keep a copy of the original image for comparison display
    original_img = img.copy()

    # 2. Convert the image into grayscale
    # Haar Cascade operates on single-channel grayscale images for faster computation
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. Load OpenCV's pretrained Haar Cascade Classifier
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(cascade_path)

    # Verify that the cascade classifier loaded properly
    if detector.empty():
        # Fallback check if the xml file is in the local folder
        detector = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        if detector.empty():
            raise SystemExit("Error: Failed to load haarcascade_frontalface_default.xml")

    # 4. Detect frontal faces using detectMultiScale()
    # scaleFactor = 1.1: image size is reduced by 10% at each image scale
    # minNeighbors = 5: specifies how many neighbors each candidate rectangle should have
    faces = detector.detectMultiScale(gray, 1.1, 5)

    # 5. Draw green bounding boxes around detected faces
    # BGR format for green is (0, 255, 0), line thickness is 2 pixels
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # 6. Display the total number of detected faces
    face_count = len(faces)
    print(f"Faces detected: {face_count}")

    # 7. Save the processed image
    cv2.imwrite(output_path, img)
    # Also save as face_output.jpg if running default
    if input_path == "input.jpg":
        cv2.imwrite("face_output.jpg", img)
    print(f"Processed image successfully saved to: {output_path}")

    # 8. Display original and processed images
    print("Displaying images. Press any key on the image window to close.")
    cv2.imshow("Original Image", original_img)
    cv2.imshow("Face Detection", img)

    # Position windows side-by-side for clear side-by-side visual comparison
    cv2.moveWindow("Original Image", 80, 120)
    cv2.moveWindow("Face Detection", 80 + original_img.shape[1] + 30, 120)

    # Wait indefinitely for a keyboard event
    cv2.waitKey(0)

    # Clean up and close all OpenCV display windows
    cv2.destroyAllWindows()
    print("Execution completed successfully.")


if __name__ == "__main__":
    main()

# 🟩 Green Shape Detector

A simple Python script that detects and counts **green-colored triangles and squares** in an image using OpenCV.

This project demonstrates basic image processing and shape detection techniques using color filtering and contour analysis.

---

## 📸 Example Output

When run, the script will:
- Show the **green color mask**
- Show the **annotated image** with detected shapes
- Print the number of green triangles and squares in the terminal

---

## ✅ Features

- Detects **triangles** and **squares** with green color
- Uses **HSV color space** for better green detection
- Filters out small noise using area thresholds
- Annotates detected shapes with labels on the image
- Displays both the green mask and final annotated image

---

## 🗂️ Project Structure

```

green-shape-detector/
├── detect_shapes.py                # Main shape detection script
├── images/
│   └── input.jpg              # Sample input image
└── README.md                  # Project documentation

````

---

## ⚙️ Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/green-shape-detector.git
cd green-shape-detector
````

2. **Install dependencies**

```bash
pip install opencv-python numpy
```

---

## ▶️ Usage

Edit the last line in `detect_shapes.py` to set your image path:

```python
image_path = "/path/to/your/image.jpg"
```

Then run the script:

```bash
python detect_shapes.py
```

---

## 📊 Output Example

```
Number of green triangles: 3
Number of green squares: 2
Final Count - Triangles: 3, Squares: 2
```

Two windows will pop up:

* One showing the **green color mask**
* One showing the **original image with detected shapes outlined and labeled**

Press any key to close the windows.

---

## 📦 Requirements

* Python 3.x
* OpenCV
* NumPy

Install via pip:

```bash
pip install opencv-python numpy
```

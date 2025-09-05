import cv2
import numpy as np

def detect_green_triangles_squares(image_path):
    # Read the image
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not load image")
        return
    
    original = image.copy()
    
    # Convert to HSV color space for better color segmentation
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    # Define range for green color in HSV
    lower_green = np.array([35, 50, 50])
    upper_green = np.array([85, 255, 255])
    
    # Create mask for green regions
    green_mask = cv2.inRange(hsv, lower_green, upper_green)
    
    # Apply morphological operations to clean up the mask
    kernel = np.ones((5,5), np.uint8)
    green_mask = cv2.morphologyEx(green_mask, cv2.MORPH_CLOSE, kernel)
    green_mask = cv2.morphologyEx(green_mask, cv2.MORPH_OPEN, kernel)
    
    # Find contours in the green mask
    contours, _ = cv2.findContours(green_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Initialize counters
    triangle_count = 0
    square_count = 0
    
    # Process each green contour
    for contour in contours:
        # Filter by area to remove small noise
        area = cv2.contourArea(contour)
        if area < 500:  # Adjust this threshold based on your image
            continue
        
        # Approximate the contour to a polygon
        epsilon = 0.04 * cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, epsilon, True)
        
        # Get the number of vertices
        vertices = len(approx)
        
        # Check if it's a triangle (3 vertices)
        if vertices == 3:
            triangle_count += 1
            # Draw the triangle
            cv2.drawContours(original, [approx], 0, (0, 0, 255), 3)  # Red outline
            cv2.putText(original, "Triangle", (approx[0][0][0], approx[0][0][1]-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
        
        # Check if it's a square/rectangle (4 vertices)
        elif vertices == 4:
            # Additional check to verify it's a square/rectangle
            x, y, w, h = cv2.boundingRect(approx)
            aspect_ratio = float(w)/h
            
            # Allow some tolerance for squares/rectangles
            if 0.8 <= aspect_ratio <= 1.2:  # Square-like
                square_count += 1
                cv2.drawContours(original, [approx], 0, (255, 0, 0), 3)  # Blue outline
                cv2.putText(original, "Square", (approx[0][0][0], approx[0][0][1]-10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    
    # Display results
    print(f"Number of green triangles: {triangle_count}")
    print(f"Number of green squares: {square_count}")
    
    # Show the processed image
    cv2.imshow('Green Mask', green_mask)
    cv2.imshow('Detected Shapes', original)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    return triangle_count, square_count

# Usage example
if __name__ == "__main__":
    image_path = "/home/mahima/Downloads/color-shapes.jpg"  # Replace with your image path
    triangles, squares = detect_green_triangles_squares(image_path)
    print(f"Final Count - Triangles: {triangles}, Squares: {squares}")

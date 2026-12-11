import numpy as np

# 1. Build the 4x4 Pixel Grid

pixels = np.arange(10, 161, 10)

image = pixels.reshape(4, 4)

print("\n========== IMAGE DATA PROCESSING TOOL ==========")

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(image)

print("Shape:", image.shape)
print("Dimensions:", image.ndim)


# 2. Pixel Indexing

print("\n--- 2. Pixel Indexing ---")

print("Top-left pixel [0, 0]:", image[0, 0])
print("Bottom-right pixel [-1, -1]:", image[-1, -1])

row = int(input("Enter row index (0-3) to inspect: "))
col = int(input("Enter column index (0-3) to inspect: "))

if 0 <= row < 4 and 0 <= col < 4:
    print("Pixel at ({}, {}) = {}".format(row, col, image[row, col]))
else:
    print("Invalid row or column index!")


# 3. Column Slicing

print("\n--- 3. Slicing & Cropping ---")

column = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= column < 4:
    print("Column {} pixels:".format(column), image[:, column])
else:
    print("Invalid column index!")


# Extract top-left 2x2 region

cropped = image[0:2, 0:2].copy()

print("\nCropped Top-Left 2x2 Region:")
print(cropped)

brightness = int(input("Enter brightness value to add to cropped patch: "))

brightened = cropped + brightness

print("Brightened Crop:")
print(brightened)

print("Original Image Top-Left [0, 0] Still Unchanged:", image[0, 0])


# 4. Reshape, Transpose & Flatten

print("\n--- 4. Reshaping & Orientation ---")

reshaped = image.reshape(2, 8)

print("Reshaped (2x8):")
print(reshaped)

transposed = image.T

print("Transposed (.T):")
print(transposed)

flattened = image.flatten()

print("Flattened to 1D:", flattened)

print("Flattened Shape:", flattened.shape)

print("\n========== PROGRAM COMPLETED ==========")
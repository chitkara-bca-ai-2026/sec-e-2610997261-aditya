#LAB -25 Scientific Data Processing 
import numpy as np
n = int(input("How many experimental readings do you want to enter? "))
data = np.array([float(input(f"Enter reading {i+1}: ")) for i in range(n)])



print("\nOriginal Array of Readings:", data)
print(f"Shape of the array: {data.shape}")
print(f"Size of the array: {data.size}")
print(f"Data type of the array: {data.dtype}")
print(f"Number of dimensions of the array: {data.ndim}")
zeros_array = np.zeros(n)   
print("\nArray of Zeros:", zeros_array)

#Accept an adjustment value(OFFSEET) from the user and add it to each element of the original array
adjustment = float(input("\nEnter an adjustment value to add to each reading: "))
adjusted_readings = data + adjustment
print("\nAdjusted Readings:", adjusted_readings)

#Accept a multiplier value(SCALING VALUE) from the user and multiply it with each element of the original array
scaling_value = float(input("\nEnter a scaling value to multiply with each reading: "))
scaled_readings = data * scaling_value
print("\nScaled Readings:", scaled_readings)
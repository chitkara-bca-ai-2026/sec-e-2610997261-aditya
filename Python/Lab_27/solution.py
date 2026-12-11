import numpy as np

print("\n========== DATA ANALYSIS & VARIATION TOOL ==========")

# 1. Read Dataset Values

n = int(input("How many values do you want to analyze? "))

data = []

for i in range(n):
    value = float(input("Enter value {}: ".format(i + 1)))
    data.append(value)

# Convert list into NumPy array
data = np.array(data)

# 2. Compute Statistical Measures

total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)

variance = np.var(data)
std = np.std(data)

print("\n--- Dataset Summary ---")

print("Values Entered :", data)
print("Total Count    :", len(data))
print("Sum            :", round(total, 2))
print("Mean (Average) :", round(mean, 2))
print("Minimum        :", round(minimum, 2))
print("Maximum        :", round(maximum, 2))

print("\n--- Spread & Variation Measures ---")

print("Variance (var) :", round(variance, 2))
print("Std Deviation  :", round(std, 2))

# 3. Spread Insight

if std < 10:
    print("Spread Insight : Low variation (values stay close to the mean).")
else:
    print("Spread Insight : High variation (values are widely spread out).")

# 4. Values Above Mean

above_mean = data[data > mean]

print("\n--- Values Above Mean ---")

print("Above-Mean Values :", above_mean)
print("Count Above Mean  :", len(above_mean))

print("\n========== PROGRAM COMPLETED ==========")

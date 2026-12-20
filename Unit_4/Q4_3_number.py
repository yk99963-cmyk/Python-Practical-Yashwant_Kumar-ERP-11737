# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer
import numpy as np

np.random.seed(42)
flat = np.random.randint(100, 1000, size=120).astype(float)   # 1D array of 120 values
flat[[5, 47, 90]] = -1                                         # inject invalid values
data = flat.reshape(30, 4)                                     # 30 days x 4 stores
weekly = data.reshape(3, 10, 4)                                # 3 blocks of 10 days
print("Shape:", data.shape, "| Weekly view:", weekly.shape)

# Replace invalid values with masked medians (column-wise)
masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0)
clean = np.where(data < 0, medians, data)
print("Invalid values replaced with column medians:", medians.round(1))

print("\nColumn-wise (per store):")
print(" Sum   :", clean.sum(axis=0))
print(" Mean  :", clean.mean(axis=0).round(2))
print(" Std   :", clean.std(axis=0).round(2))
print(" Argmax (best day):", clean.argmax(axis=0))
print("Row-wise (per day) first 5 sums:", clean.sum(axis=1)[:5])

print("\nSlices:")
print(" Block 2, Store 3:", weekly[1, :, 2])
print(" Days 1-3, Stores 1-2:\n", clean[:3, :2])

p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile = {p90:.1f}; outliers ({outliers.size}):", outliers)

share = clean / clean.sum(axis=1, keepdims=True) * 100          # broadcasting
print("\nPercentage share of day 1:", share[0].round(2))
with_tax = clean * 1.18                                          # broadcasting scalar
print("Day 1 with 18% tax:", with_tax[0].round(2))
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)   # broadcasting row vector
print("Normalized day 1:", normalized[0].round(3))

'''<p>Write a function `my_variance(values, sample=True)` that follows the formula (sum of squared differences from the mean, 
divided by n - 1 or n), and a function `my_std` built on it. Apply both to each branch and check the results with `
np.isclose` against pandas `.var()` / `.std()` and NumPy `np.var` / `np.std`. Hint: `np.std` and `np.var` default to `ddof=0`, 
while pandas defaults to `ddof=1`.</p>'''

import numpy as np
import pandas as pd

# Function to calculate Variance
def my_variance(values, sample=True):
    n = len(values)
    mean = sum(values) / n

    squared_diff = [(x - mean)**2 for x in values]

    if sample:
        return sum(squared_diff) / (n - 1)
    else:
        return sum(squared_diff) / n


# Function to calculate Standard Deviation
def my_std(values, sample=True):
    return my_variance(values, sample) ** 0.5


# Example data for branches
branches = {
    "Ahmedabad": [10, 20, 30, 40, 50],
    "Surat": [15, 25, 35, 45, 55],
    "Vadodara": [20, 30, 40, 50, 60]
}

# Apply functions to each branch
for branch, values in branches.items():

    print("\nBranch:", branch)

    variance = my_variance(values)
    std = my_std(values)

    print("My Variance:", variance)
    print("My Standard Deviation:", std)

    # Compare with Pandas
    print("Pandas Variance:", pd.Series(values).var())
    print("Pandas SD:", pd.Series(values).std())

    # Compare with NumPy
    print("NumPy Variance:", np.var(values, ddof=1))
    print("NumPy SD:", np.std(values, ddof=1))

    # Check results
    print("Variance Match:",
          np.isclose(variance, pd.Series(values).var()))

    print("SD Match:",
          np.isclose(std, np.std(values, ddof=1)))
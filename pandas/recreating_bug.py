import pandas as pd
import numpy as np

print(f"pandas version: {pd.__version__}")

# Test for pd.array with None and dtype=str
print("\n--------- pd.array([1, None], dtype=str) ---------")
_array = pd.array([1, None], dtype=str)
print(f"Result: {_array}\n~~~~~~~~~~~~~")
print(f"dtype: {_array.dtype}\n~~~~~~~~~~~~~~~~~~~~~~")
print(f"_array[1] value: {repr(_array[1])}")

# Test for pd.series
print("\n\n--------- pd.Series([1, None], dtype=str) ---------")
_series = pd.Series([1, None], dtype=str).array
print(f"Result: {_series}\n~~~~~~~~~~~~~")
print(f"dtype: {_series.dtype}\n~~~~~~~~~~~~~~~~~~~~~~")
print(f"_series[1] value: {repr(_series[1])}")

# Checks if the results are same
if str(_array[1]) == "None" and _array.dtype != _series.dtype:
    print("\n[BUG FOUND] pd.array returned the 'None' string literal instead of the null value.")
else:
    print("\n[FIXED] pd.array and pd.series have the same result")
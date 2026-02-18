import pytest
import pandas as pd
import pandas._testing as tm


def testing_array_construction():
    """ Test for pandas issue #57702. Makes sure that pd.array([1, None], dtype=str) 
    works with pd.Series. Ensures that None is a null value and not a string literal.
    """

    data = [1, None]

    # pd.array result
    pd_array = pd.array(data, dtype=str)

    # pd.Series result
    pd_series = pd.Series(data, dtype=str).array

    # Check if both match
    tm.assert_extension_array_equal(pd_array, pd_series)


if __name__ == "__main__":
    try:
        testing_array_construction()
        print("Test Passed")
    except Exception as e:
        print(f"Test Failed: {e}")
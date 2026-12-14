
def print_com731(count=3):
    """Print the COM731 module identifier the required number of times."""
    for _ in range(count):
        print("\033[1mCOM731\033[0m")


def filter_dataframe(dataframe, column, value):
    """Filter a DataFrame column using a case-insensitive exact match."""
    return dataframe[
        dataframe[column].astype(str).str.strip().str.lower()
        == str(value).strip().lower()
    ]

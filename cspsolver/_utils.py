from typing import Callable


def split_line(line: str, delimiter: str, expected_cols: int) -> list[str] | None:
    cols = line.split(delimiter)

    if not cols or len(cols) != expected_cols:
        return None

    return [col.strip() for col in cols]


def process_file(
    path: str,
    cols_len: int,
    func: Callable,
    header_row: bool = True,
    delimiter: str = ','
    ) -> list:

    result = []

    with open(path, 'r') as file:
        line = file.readline()
        if header_row:
            line = file.readline()

        while line:
            cols = split_line(line, delimiter, cols_len)
            
            if not cols:
                continue

            result.append(func(cols))
            line = file.readline()

    return result


def has_duplicates(lst: list, key_func):
    """
    Returns True if there are duplicates in the list based on the provided key function.

    Parameters:
    lst (list): The list to check for duplicates.
    key_func (function): A lambda function to extract the key for comparison.

    Returns:
    bool: True if duplicates exist, False otherwise.
    """
    seen = set()
    for item in lst:
        key = key_func(item)
        if key in seen:
            return True
        seen.add(key)
    return False


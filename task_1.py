from typing import List, Tuple


def find_min_max(arr: List[int]) -> Tuple[int, int]:
    n = len(arr)
    # Базовий випадок
    if n == 1:
        return (arr[0], arr[0])
    elif n == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    else:
        mid = n // 2
        left_min, left_max = find_min_max(arr[:mid])
        right_min, right_max = find_min_max(arr[mid:])
        return (min(left_min, right_min), max(left_max, right_max))

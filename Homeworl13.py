def lower_bound(arr, target):
    low = 0
    high = len(arr)

    while low < high:
        mid = low + (high - low) // 2
        if arr[mid] >= target:
            high = mid
        else:
            low = mid + 1

    return low


def upper_bound(arr, target):
    low = 0
    high = len(arr)

    while low < high:
        mid = low + (high - low) // 2
        if arr[mid] > target:
            high = mid
        else:
            low = mid + 1

    return low


def count_occurrences(arr, target):
    return upper_bound(arr, target) - lower_bound(arr, target)


arr = [1, 2, 4, 4, 4, 5, 6, 8, 9]
target = 4

print("Кількість входжень:", count_occurrences(arr, target))
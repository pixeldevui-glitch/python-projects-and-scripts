def linear_search(arr: list[int], target: int) -> tuple[int, int]:
    for steps, val in enumerate(arr, start=1):
        if val == target:
            return steps - 1, steps
    return -1, len(arr)


def binary_search(arr: list[int], target: int) -> tuple[int, int]:
    lo, hi, steps = 0, len(arr) - 1, 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid, steps
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, steps


if __name__ == "__main__":
    data = list(range(1, 1001))
    target = 943
    _, lin_steps = linear_search(data, target)
    _, bin_steps = binary_search(data, target)
    print(f"Target #{target} in 1,000 items:")
    print(f"  Linear Search O(n)    : {lin_steps} checks")
    print(f"  Binary Search O(log n): {bin_steps} checks ({lin_steps / bin_steps:.1f}x fewer!)")

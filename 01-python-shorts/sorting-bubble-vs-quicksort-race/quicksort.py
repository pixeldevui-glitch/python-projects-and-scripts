def bubble_sort_count(arr: list[int]) -> tuple[list[int], int]:
    a = arr.copy()
    swaps = 0
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
    return a, swaps


def quicksort_count(arr: list[int]) -> tuple[list[int], int]:
    a = arr.copy()
    swaps = 0

    def qs(lo: int, hi: int) -> None:
        nonlocal swaps
        if lo >= hi:
            return
        pivot = a[hi]
        p = lo
        for i in range(lo, hi):
            if a[i] < pivot:
                if i != p:
                    a[i], a[p] = a[p], a[i]
                    swaps += 1
                p += 1
        a[p], a[hi] = a[hi], a[p]
        swaps += 1
        qs(lo, p - 1)
        qs(p + 1, hi)

    qs(0, len(a) - 1)
    return a, swaps


if __name__ == "__main__":
    data = [19, 5, 22, 11, 2, 16, 24, 8, 14, 1, 20, 9, 23, 4, 15, 7, 21, 12, 3, 18, 6, 13, 17, 10]
    b_sorted, b_swaps = bubble_sort_count(data)
    q_sorted, q_swaps = quicksort_count(data)
    assert b_sorted == q_sorted
    print(f"24 items sorted:")
    print(f"  Bubble Sort O(n^2)    : {b_swaps} swaps")
    print(f"  QuickSort O(n log n)  : {q_swaps} swaps")

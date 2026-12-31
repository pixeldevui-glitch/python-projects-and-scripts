"""Python Generators & yield (Part 1: Pause/Resume + O(1) RAM) - PixelDev UI (Jan 3 Night)."""
import sys


def count_up():
    n = 1
    while True:
        yield n  # Pause execution and emit n
        n += 1   # Resume right here on next(g)


# Memory comparison: eager list vs lazy generator object
eager_list = [x for x in range(1_000_000)]
lazy_gen = (x for x in range(1_000_000))
print(f"List RAM (1M items):      {sys.getsizeof(eager_list) / (1024 * 1024):.2f} MB")
print(f"Generator object size:    {sys.getsizeof(lazy_gen)} bytes")

g = count_up()
print("next(g) #1:", next(g))
print("next(g) #2:", next(g))
print("next(g) #3:", next(g))

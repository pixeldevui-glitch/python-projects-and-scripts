"""Python Generators Part 2: Chaining Zero-RAM Streaming Pipelines - PixelDev UI (Jan 4 Night)."""
import sys


# Streaming generator pipeline (pulls 1 value end-to-end at a time)
nums = range(1, 6)
evens = (x for x in nums if x % 2 == 0)
sq = (x * x for x in evens)

print(f"Generator stage sizes: evens={sys.getsizeof(evens)}B, sq={sys.getsizeof(sq)}B")
print("Streaming values:")
for val in sq:
    print(" ->", val)

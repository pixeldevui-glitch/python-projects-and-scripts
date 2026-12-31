"""Python For Loop & Iterator Flow - PixelDev UI (Jan 4 Morning)."""

nums = [10, 20, 30]
output = []

# Equivalent to: for x in nums: output.append(x)
it = iter(nums)
while True:
    try:
        x = next(it)
        output.append(x)
        print(f"next(it) -> {x}, output = {output}")
    except StopIteration:
        print("StopIteration raised -> loop terminated cleanly!")
        break

print("Final output:", output)

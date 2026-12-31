# Python Generators & yield (Part 1 of 2)

Shows how `yield` freezes local variables and instruction position inside an `O(1)` frame, resuming cleanly on each `next(g)` call instead of building millions of items upfront in RAM.

## Run
```bash
python gen_yield.py
```

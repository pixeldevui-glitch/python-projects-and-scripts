# Python asyncio Event Loop Demo

Compares sequential synchronous blocking (`time.sleep`) against single-thread `asyncio.gather()` concurrency (`await asyncio.sleep`), demonstrating how `await` yields control during I/O wait instead of blocking other tasks.

## Run Locally
```bash
python async_demo.py
```
Requires Python 3.7+ standard library only.

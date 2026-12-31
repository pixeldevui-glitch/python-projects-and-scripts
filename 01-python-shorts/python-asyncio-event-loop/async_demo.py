"""Sync Blocking vs asyncio.gather() Single-Thread Concurrency Demo."""
import asyncio
import time


def sync_fetch(task_id, delay=0.3):
    print(f'[SYNC ] start fetch({task_id})')
    time.sleep(delay)
    print(f'[SYNC ] done  fetch({task_id})')
    return f'done {task_id}'


async def async_fetch(task_id, delay=0.3):
    print(f'[ASYNC] start fetch({task_id}) -> await')
    await asyncio.sleep(delay)  # yields control back to Event Loop!
    print(f'[ASYNC] done  fetch({task_id})')
    return f'done {task_id}'


async def main():
    t0 = time.perf_counter()
    sync_res = [sync_fetch(1), sync_fetch(2), sync_fetch(3)]
    sync_elapsed = time.perf_counter() - t0

    t1 = time.perf_counter()
    async_res = await asyncio.gather(async_fetch(1), async_fetch(2), async_fetch(3))
    async_elapsed = time.perf_counter() - t1

    print(f'\nSync  total: {sync_elapsed:.2f}s -> {sync_res}')
    print(f'Async total: {async_elapsed:.2f}s -> {async_res}')
    assert sync_res == list(async_res) and async_elapsed < sync_elapsed * 0.6


if __name__ == '__main__':
    asyncio.run(main())

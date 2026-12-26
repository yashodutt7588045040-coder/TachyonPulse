import asyncio
import os


async def wait_for_result():
    await asyncio.sleep(120)


async def process_request():
    await wait_for_result()


async def main():
    task = asyncio.create_task(process_request(), name="week2-demo")
    print("PID:", os.getpid(), flush=True)
    await task


asyncio.run(main())
import asyncio
import time

# 1. Define an asynchronous function (coroutine)
async def fetch_data(id: int, delay: int):
    print(f"Task {id}: Fetching data...")
    # Simulate a network or database delay without blocking other tasks
    await asyncio.sleep(delay)
    print(f"Task {id}: Data received!")
    return {"id": id, "data": f"Sample {id}"}

# 2. Main entry point for the async code
async def main():
    print("Program started.")
    
    # Awaiting a single coroutine pauses main until it completes
    result = await fetch_data(1, 3)
    print(f"Result: {result}")
    start_time = time.perf_counter()
    results = await asyncio.gather(
        fetch_data(1, 3),
        fetch_data(2, 1),
        fetch_data(3, 2)
    )
    end_time = time.perf_counter()
    print(f"\nAll tasks completed: {results}")
    print(f"Total time elapsed: {end_time - start_time:.2f} seconds")
    print("Program finished.")

# 3. Start the event loop and run the main routine
if __name__ == "__main__":
    asyncio.run(main())

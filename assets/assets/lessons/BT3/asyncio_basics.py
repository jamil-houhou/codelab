import asyncio
import time

async def download(name, seconds):
    print(f"Start {name}")
    await asyncio.sleep(seconds)        # waits without blocking the others
    print(f"Done  {name} ({seconds}s)")
    return name

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        download("photo.jpg", 1.0),
        download("video.mp4", 1.5),
        download("notes.pdf", 0.5),
    )
    print("All done:", results)
    print(f"Total time: {time.perf_counter() - start:.1f}s (not 3.0s!)")

asyncio.run(main())

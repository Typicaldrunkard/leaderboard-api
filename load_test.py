import asyncio
import httpx
import time
import statistics

BASE_URL = "https://YOUR-APP.fly.dev"  # replace after deploy
CONCURRENT = 100
TOTAL_REQUESTS = 1000

async def worker(client, worker_id, results):
    for i in range(TOTAL_REQUESTS // CONCURRENT):
        start = time.perf_counter()
        try:
            r = await client.post(
                f"{BASE_URL}/score",
                json={"id": f"user-{worker_id}-{i}", "score": i * 10, "name": "test"}
            )
            latency = time.perf_counter() - start
            results.append(("POST", r.status_code, latency))
        except Exception as e:
            results.append(("POST", 0, 0.0))

async def main():
    results = []
    async with httpx.AsyncClient(timeout=30.0, limits=httpx.Limits(max_connections=200)) as client:
        tasks = [worker(client, i, results) for i in range(CONCURRENT)]
        t0 = time.time()
        await asyncio.gather(*tasks)
        elapsed = time.time() - t0

    successes = [r for r in results if r[1] == 200]
    latencies = [r[2] for r in successes]

    print(f"Total requests: {len(results)}")
    print(f"Success: {len(successes)} ({len(successes)/len(results)*100:.1f}%)")
    print(f"Failed: {len(results) - len(successes)}")
    print(f"Total time: {elapsed:.2f}s")
    print(f"Requests/sec: {len(results)/elapsed:.1f}")
    if latencies:
        print(f"Avg latency: {statistics.mean(latencies)*1000:.1f}ms")
        print(f"P99 latency: {sorted(latencies)[int(len(latencies)*0.99)]*1000:.1f}ms")

if __name__ == "__main__":
    asyncio.run(main())
Here are your revision notes for **Asynchronous Programming in Python**. You can save these in your AI Engineering learning documentation.

# **Python Async Programming — Revision Notes**

Completed learning module

## **1. What is asynchronous programming?**

Asynchronous programming allows a program to perform other tasks while waiting for an operation to complete.

It is especially useful for I/O-bound operations such as:

- Calling external APIs.
- Database queries.
- Reading and writing files.
- Communicating with LLM providers.
- Generating embeddings through external services.

**Example:** While waiting for an OpenAI API response, Python can execute other asynchronous tasks instead of sitting idle.

## **2. Synchronous vs asynchronous**

| Synchronous                       | Asynchronous                         |
| --------------------------------- | ------------------------------------ |
| Executes sequentially             | Can switch between waiting tasks     |
| Blocks during synchronous waiting | Yields control during `await`        |
| Simpler execution model           | Requires async-compatible operations |
| Useful for CPU and simple tasks   | Useful for I/O-bound workloads       |

## **3. Three important keywords**

| Keyword   | Meaning                                                     |
| --------- | ----------------------------------------------------------- |
| `async`   | Declares a coroutine function                               |
| `await`   | Suspends the current coroutine until an awaitable completes |
| `asyncio` | Python library for asynchronous programming                 |

Example:

```python
import asyncio

async def fetch_data():
    await asyncio.sleep(2)
    return "Data received"

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())
```

Important: Calling an `async def` function creates a coroutine object. It does not execute the coroutine to completion until it is awaited or scheduled.

## **4. Event loop**

The event loop manages asynchronous tasks.

Its responsibilities include:

- Scheduling coroutines.
- Switching between tasks when they yield control.
- Resuming tasks when awaited operations become ready.
- Managing asynchronous execution.

Think of it as the coordinator of asynchronous tasks.

## **5. Sequential execution vs concurrency**

**Sequential execution**

```python
import asyncio

async def task_a():
    await asyncio.sleep(3)
    return "A completed"

async def task_b():
    await asyncio.sleep(2)
    return "B completed"

async def main():
    a = await task_a()
    b = await task_b()

    print(a, b)

asyncio.run(main())
```

Approximate time: 5 seconds.

**Concurrent execution**

```python
async def main():
    results = await asyncio.gather(
        task_a(),
        task_b()
    )

    print(results)

asyncio.run(main())
```

Approximate time: 3 seconds.

`asyncio.gather()` schedules multiple awaitables concurrently and returns their results in input order.

## **6. asyncio.create_task()**

Use `create_task()` to schedule a coroutine to run concurrently.

```python
async def main():
    task1 = asyncio.create_task(task_a())
    task2 = asyncio.create_task(task_b())

    result1 = await task1
    result2 = await task2

    print(result1, result2)
```

Difference:

- `await task_a()` waits for that coroutine directly.
- `asyncio.create_task(task_a())` schedules it as a task so other work can run while it is pending.

## **7. Concurrency control — asyncio.Semaphore**

A semaphore limits how many tasks can enter a particular section simultaneously.

```python
semaphore = asyncio.Semaphore(3)

async def process_document(document):
    async with semaphore:
        print(f"Processing {document}")
        await asyncio.sleep(2)
```

If 10 tasks are created, only 3 can hold the semaphore simultaneously.

**Why use it?**

- Prevent excessive API requests.
- Control resource consumption.
- Reduce the risk of provider rate limits.
- Manage concurrent database operations.

Remember: A semaphore is normally local to one process/event loop, not a global limit across distributed workers.

## **8. Timeout handling**

A timeout prevents an operation from waiting indefinitely.

```python
async def fetch_data():
    await asyncio.sleep(10)
    return "Completed"

async def main():
    try:
        async with asyncio.timeout(3):
            result = await fetch_data()
            print(result)

    except TimeoutError:
        print("Request timed out")

asyncio.run(main())
```

Here, the operation has 3 seconds to complete.

Alternative:

```python
await asyncio.wait_for(fetch_data(), timeout=3)
```

## **9. Task cancellation**

Cancellation requests an asynchronous task to stop.

```python
async def process():
    try:
        print("Started")
        await asyncio.sleep(10)
        print("Completed")

    except asyncio.CancelledError:
        print("Task cancelled")
        raise
```

Cancellation is cooperative. A task generally receives cancellation at an await point.

Re-raise `CancelledError` after cleanup so cancellation propagates correctly.

## **10. HTTPX — Asynchronous HTTP requests**

HTTPX allows asynchronous communication with external APIs.

Install:

```bash
pip install httpx
```

Example:

```python
import httpx

async def fetch_data():
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(
            "https://httpbin.org/get"
        )

        response.raise_for_status()

        return response.json()
```

Important methods:

| Method               | Purpose                                                    |
| -------------------- | ---------------------------------------------------------- |
| `AsyncClient()`      | Creates async HTTP client                                  |
| `client.get()`       | Sends GET request                                          |
| `client.post()`      | Sends POST request                                         |
| `response.json()`    | Reads JSON response                                        |
| `raise_for_status()` | Raises an HTTP status exception for unsuccessful responses |

For production FastAPI applications, prefer reusing an HTTP client through application lifespan management rather than creating a new connection pool for every incoming request.

## **11. Common errors to avoid**

| Mistake                                                  | Correct approach                     |
| -------------------------------------------------------- | ------------------------------------ |
| Calling async function without awaiting or scheduling it | Use `await` or `create_task()`       |
| Using `time.sleep()` inside async code                   | Use `await asyncio.sleep()`          |
| Making blocking HTTP calls inside async endpoints        | Use HTTPX AsyncClient                |
| Launching unlimited API calls                            | Use concurrency limits               |
| Waiting forever for external APIs                        | Configure timeouts                   |
| Swallowing cancellation exceptions                       | Clean up and re-raise cancellation   |
| Creating an HTTP client for every operation              | Reuse an appropriately scoped client |

## **12. How async fits into an AI backend**

**FastAPI**

Receives document processing request

**Async orchestration**

asyncio.gather()

**Embedding API**

**Database API**

**Combined result**

Return processed data

import asyncio
import logging
import time

logging.basicConfig(level=logging.INFO, force=True)

async def async_route():
    logging.info("async_route 1 started")
    await asyncio.sleep(5)
    logging.info("async_route 1 finished")
    return {"msg": "async"}

async def async_route2():
    logging.info("async_route 2 started")
    await asyncio.sleep(3)
    logging.info("async_route 2 finished")
    return {"msg": "async"}

async def ticker():
    """
    메인 쓰레드가 살아 있는 것을 표현하기 위한 ticker 함수입니다.
    이 함수는 0.2초마다 로그를 출력합니다.
    """
    while True:
        logging.info("ticker started")
        await asyncio.sleep(0.2)

async def main():
    start = time.time()
    tick_task = asyncio.create_task(ticker())

    logging.info("=== Start ===")
    async_route_task = asyncio.create_task(async_route())
    async_route_task2 = asyncio.create_task(async_route2())

    async_route_task_result = await async_route_task  # async_route가 끝날 때까지 기다림
    logging.info(f"async_route_task_1_result finished: {async_route_task_result}")
    async_route_task2_result = await async_route_task2  # async_route2가 끝날 때까지 기다림
    logging.info(f"async_route_task_2_result finished: {async_route_task2_result}")

    elapsed = time.time() - start
    logging.info(f"took {elapsed:.2f} seconds")
    logging.info("=== END ===")

if __name__ == "__main__":
    asyncio.run(main())

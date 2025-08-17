import asyncio
import logging
import time

logging.basicConfig(level=logging.INFO, force=True)

async def async_route():
    logging.info("async_route 1 started")
    await asyncio.sleep(3)
    logging.info("async_route 1 finished")
    return {"msg": "async"}

async def async_route2():
    logging.info("async_route 2 started")
    await asyncio.sleep(5)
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
    result1 = await async_route()   # 원래 예시로 동기 함수를 써야하지만 비동기 함수를 써도 동기적으로 동작함을 보여주기 위한 예시임
    logging.info(f"result1_result finished: {result1}")
    result2 = await async_route2()
    logging.info(f"result2_result finished: {result2}")

    elapsed = time.time() - start
    logging.info(f"took {elapsed:.2f} seconds")
    logging.info("=== END ===")

if __name__ == "__main__":
    asyncio.run(main())

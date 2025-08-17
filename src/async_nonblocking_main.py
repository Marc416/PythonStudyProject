import asyncio
import logging
import time

logging.basicConfig(level=logging.INFO, force=True)

async def async_route():
    logging.info("async_route started")
    await asyncio.sleep(3)  # 3초 걸림
    logging.info("async_route finished")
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
    ticker_task = asyncio.create_task(ticker())

    logging.info("=== Start ===")
    asyncio.create_task(async_route())
    elapsed = time.time() - start
    logging.info(f"took {elapsed:.2f} seconds")
    logging.info("=== END ===")
    await ticker_task


if __name__ == "__main__":
    asyncio.run(main())

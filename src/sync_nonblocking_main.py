import threading
import logging
import time
from time import sleep

logging.basicConfig(level=logging.INFO, force=True)

def sync_route():
    logging.info("sync_route 1 started")
    time.sleep(5)  # 1초 걸림
    logging.info("sync_route 1 finished")
    return {"msg": "sync"}

def sync_route2():
    logging.info("sync_route 2 started")
    time.sleep(3)  # 1초 걸림
    logging.info("sync_route 2 finished")
    return {"msg": "sync"}

def ticker():
    """
    메인 쓰레드가 살아 있는 것을 표현하기 위한 ticker 함수입니다.
    이 함수는 0.2초마다 로그를 출력합니다.
    """
    while True:
        logging.info("ticker started")
        sleep(0.2)  # sleep을 사용하여 비동기적으로 동작하지 않도록 함

def main():
    start = time.time()
    logging.info("=== Start ===")
    result = {}
    thicker_thread = threading.Thread(target=lambda: result.update(ticker()))
    thicker_thread.start()

    # sync_route를 다른 스레드에서 실행
    thread = threading.Thread(target=lambda: result.update(sync_route()))
    thread.start()

    thread2 = threading.Thread(target=lambda: result.update(sync_route2()))
    thread2.start()

    # thread.join()  # sync_route가 끝날 때까지 기다림
    # thread2.join()  # sync_route2가 끝날 때까지 기다림

    elapsed = time.time() - start
    logging.info(f"took {elapsed:.2f} seconds")
    logging.info("=== END ===")

if __name__ == "__main__":
    main()

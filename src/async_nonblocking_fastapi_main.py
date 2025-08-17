import asyncio
import logging
from fastapi import FastAPI, Request

app = FastAPI()
logging.basicConfig(level=logging.INFO, force=True)

async def request_log(request: Request):
    try:
        logging.info(f"Request: {request.method} {request.url}")
        await asyncio.sleep(10)  # 예시: I/O 작업 시뮬레이션
        logging.info("Request log completed")
    except Exception as e:
        logging.error(f"Error in request_log: {e}")

@app.get("/")
async def read_root(request: Request):
    asyncio.create_task(request_log(request))
    return {"Hello": "World"}
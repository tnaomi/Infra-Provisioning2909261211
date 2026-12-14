from fastapi import FastAPI
from contextlib import asynccontextmanager
import redis.asyncio as redis
import redis_endpoints as rf
import dotenv

config = dotenv.dotenv_values(".env*")

@asynccontextmanager
async def lifespan(app: FastAPI):
  """ Creates a global Redis client from a connnection pool and ties it to Fastapi's startup and teardown handling """
  global r 

  connection_url: str = config.get("REDIS_CONN_URL", "redis://127.0.0.1") # type: ignore # defaults to local host
  pool= redis.ConnectionPool.from_url(connection_url)
  r= redis.Redis(decode_responses= True).from_pool(pool)
  try:
    yield
  finally:
    await r.aclose()


app = FastAPI(lifespan=lifespan)

app.include_router(router=rf.router)

@app.get("/health-check")
def health_check():
    return "Great!"




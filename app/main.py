from fastapi import FastAPI

from app.routers import router


app = FastAPI(title="Phone-Address Service")

app.include_router(router)


@app.get("/")
async def main():
    """Приветственный эндпоинт"""
    return {"message": "Hello, user!"}
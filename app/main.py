from fastapi import FastAPI

from app.routers import health_router, phone_router


app = FastAPI(title="Phone-Address Service")

app.include_router(health_router.router)
app.include_router(phone_router.router)

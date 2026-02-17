import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import Model, engine
from routers.books import router as books_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)

    print("Готова к работе")
    yield
    print("Выключение сервера")



app = FastAPI(lifespan=lifespan)
app.include_router(books_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
from fastapi import FastAPI, HTTPException

from routes.user_routes import router

from exceptions.handlers import (
    http_exception_handler,
    general_exception_handler
)

app = FastAPI()


app.include_router(router)


app.add_exception_handler(
    HTTPException,
    http_exception_handler
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)
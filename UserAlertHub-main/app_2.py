from fastapi import FastAPI
from pydantic import BaseModel
from loguru import logger
app = FastAPI()


class HookModel(BaseModel):
    event: str
    user_id: int


# Adding a user
@app.post("/webhook/")
def hook_logic(data: HookModel) -> dict:
    if data.event == "new_user":
        logger.info(f"Added user with ID {data.user_id}!")
    elif data.event == "dell_user":
        logger.info(f"User with ID deleted {data.user_id}!")
    elif data.event == "plus_age":
        logger.info(f"User ID {data.user_id} has grown up by a year!!")
    return {"status": "ok"}
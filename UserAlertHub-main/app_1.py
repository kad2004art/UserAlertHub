from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

from utils import send_post_request, send_telegram_message

app = FastAPI()


# User model
class User(BaseModel):
    id: int
    name: str
    age: int


# User storage (in memory)
users = []


# Adding a user
@app.post("/users/", response_model=User)
async def create_user(user: User):
    users.append(user)
    await send_post_request({"user_id": user.id, "event": "new_user"})
    await send_telegram_message(f"<b>Warning!</b> There is a new user in your system.\n\n"
                                f"His ID {user.id}\n"
                                f"Age: {user.age}")
    return user


# Getting all users
@app.get("/users/", response_model=List[User])
async def get_users():
    return users


# Getting a user by ID
@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


# Increase user age by 1 year
@app.put("/users/{user_id}/increment-age", response_model=User)
async def increment_user_age(user_id: int):
    for user in users:
        if user.id == user_id:
            user.age += 1
            await send_post_request({"user_id": user.id, "event": "plus_age"})
            return user
    raise HTTPException(status_code=404, detail="User not found")


# Deleting a user
@app.delete("/users/{user_id}", response_model=User)
async def delete_user(user_id: int):
    for index, user in enumerate(users):
        if user.id == user_id:
            deleted_user = users.pop(index)
            await send_post_request({"user_id": user.id, "event": "dell_user"})
            return deleted_user
    raise HTTPException(status_code=404, detail="User not found")

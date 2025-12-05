from contextlib import asynccontextmanager
from aiogram.filters import CommandStart, Command
from fastapi import FastAPI, Request, HTTPException
from aiogram import Bot, Dispatcher, types
from aiogram.types import Update
from config import settings
from loguru import logger

BOT_TOKEN = settings.BOT_TOKEN
WEBHOOK_URL = settings.WEBHOOK_URL
WEBHOOK_PATH = settings.WEBHOOK_PATH

# Initializing the bot and dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@asynccontextmanager
async def lifespan(app: FastAPI):
    webhook_url = f"{WEBHOOK_URL}{WEBHOOK_PATH}"
    await bot.set_webhook(url=webhook_url,
                          allowed_updates=dp.resolve_used_update_types(),
                          drop_pending_updates=True)
    await bot.send_message(chat_id=settings.TG_ID, text="Bot launched!")
    logger.info(f"Webhook installed: {webhook_url}")
    yield
    await bot.send_message(chat_id=settings.TG_ID, text="Bot stopped!")
    await bot.delete_webhook()
    logger.info("Webhook deleted!")


app = FastAPI(lifespan=lifespan)


@app.post(WEBHOOK_PATH)
async def webhook_handler(request: Request):
    # Webhook handler.
    try:
        update = Update(**await request.json())
        await dp.feed_update(bot, update)
        return {"status": "ok"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# A simple /start command handler
@dp.message(CommandStart())
async def start_command_handler(message: types.Message):
    await message.answer(f"Hello, {message.from_user.first_name}! I'm an Aiogram 3 bot with webhooks 🤖")


# /help command handler
@dp.message(Command("help"))
async def help_command_handler(message: types.Message):
    await message.answer("I can respond to the /start and /help commands. Try it!")

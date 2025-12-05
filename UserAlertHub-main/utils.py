import httpx
from fastapi import HTTPException
from config import settings


TELEGRAM_BOT_TOKEN = settings.BOT_TOKEN
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"
APP_2_HOOK_URL = settings.APP_2_URL


async def send_post_request(data: dict):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(APP_2_HOOK_URL, json=data)
            response.raise_for_status()
            response_data = response.json()
            if response_data.get("status") != "ok":
                raise HTTPException(
                    status_code=400,
                    detail=f"Error on the hook side: {response_data.get('message', 'Unknown Error')}"
                )
            return True
        except httpx.RequestError as e:
            raise HTTPException(
                status_code=500,
                detail=f"Error connecting to hook: {str(e)}"
            )


async def send_telegram_message(text: str):
    async with httpx.AsyncClient() as client:
        try:
            # Forming a URL and data for the request
            url = f"{TELEGRAM_API_URL}/sendMessage"
            payload = {"chat_id": settings.TG_ID, "text": text, "parse_mode": "HTML"}

            # Sending a request to the Telegram API
            response = await client.post(url, json=payload)
            response.raise_for_status()

            # Checking the response from the Telegram API
            response_data = response.json()
            if not response_data.get("ok"):
                raise HTTPException(
                    status_code=400,
                    detail=f"Telegram API error: {response_data.get('description', 'Unknown error')}"
                )

            return True  # Successful message sending

        except httpx.RequestError as e:
            raise HTTPException(
                status_code=500,
                detail=f"Error connecting to Telegram API: {str(e)}"
            )
import os

from typing import Optional, Annotated

from fastapi import FastAPI, Query, HTTPException

from fastapi.responses import PlainTextResponse

app = FastAPI()

WHATSAPP_VERIFY_TOKEN = os.environ.get("WHATSAPP_VERIFY_TOKEN")


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}


@app.get("/webhook", response_class=PlainTextResponse)
async def webhook(hub_mode: Annotated[str | None, Query(alias="hub.mode")],
                  hub_challenge: Annotated[str | None, Query(alias="hub.challenge")],
                  hub_verify: Annotated[str | None, Query(alias="hub.verify_token")]):
    if hub_mode == "subscribe" and hub_verify == WHATSAPP_VERIFY_TOKEN:
        return hub_challenge
    else:
        raise HTTPException(status_code=403)

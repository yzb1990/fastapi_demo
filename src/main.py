from typing import Union

from fastapi import FastAPI
from pydantic import BaseModel
import fastapi_cdn_host

from src.database import app as hero_router

app = FastAPI()

fastapi_cdn_host.patch_docs(app)

app.include_router(hero_router)


class Item(BaseModel):
    name: str
    price: float
    is_offer: Union[bool, None] = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}
# Starter code for the FastAPI REST API assignment

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


app = FastAPI(title="FastAPI Items API")


class Item(BaseModel):
    name: str
    price: int = Field(ge=0)
    description: str | None = None


@app.get("/")
def read_root():
    # TODO: Return a welcome message.
    pass


@app.get("/health")
def health_check():
    # TODO: Return {"status": "ok"}.
    pass


# TODO: Implement dynamic and query parameter routes.


items: dict[int, Item] = {}
next_item_id = 1


# TODO: Implement create, read, update, and delete item routes.

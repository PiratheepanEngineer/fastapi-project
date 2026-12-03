from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI(title="Sweet Crumbs API")

MENU = {
    1: {"name": "Chocolate Cake", "price": 18.0},
    2: {"name": "Sourdough Loaf", "price": 7.0},
    3: {"name": "Croissant", "price": 4.0},
    4: {"name": "Flat White", "price": 5.0},
}
ORDERS = [
    {"id": 1001, "item": "Chocolate Cake"},
    {"id": 1002, "item": "Sourdough Loaf"},
    {"id": 1003, "item": "Croissant"},
]

def pagination(skip: int = 0, limit: int = 3):
    return {"skip": skip, "limit": limit}

PageDep = Annotated[dict, Depends(pagination)]

@app.get("/menu/")
def list_menu(page: PageDep):
    items = list(MENU.values())
    return items[page["skip"] : page["skip"] + page["limit"]]
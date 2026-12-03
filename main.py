from http.client import HTTPException

from fastapi  import FastAPI, Query, status
from typing import Annotated

from model import CustomerIn, CustomerOut, MenuItem, MenuItemPublic, Order
from routers import user_router, order_router



app = FastAPI(title="Sweet Crumbs API")

app.include_router(user_router.router)
app.include_router(order_router.router)

@app.get("/menu/")
def list_menu(skip: int = 0, limit: int = 3):
    return {"menu": ["Chocolate Cake", "Vanilla Ice Cream", "Strawberry Tart"]}

@app.get("/search/")
def search_menu(q: Annotated[str | None, Query(min_length=3, max_length=30)] = None,
                category: str | None = None,
                max_price: Annotated[float, Query(description="Maximum price")] = 100.0,
                vegan: bool = False,
                ):
  
    return {"query": q, "category": category, 
            "max_price": max_price, "vegan": vegan}


@app.post("/customers/", response_model=CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(customer: CustomerIn):
    saved = {"id": 7, **customer.model_dump()}
    return saved

ITEMS = {1: MenuItem(id=1, name="Chocolate Cake", price=18.0, cost=6.5)}


@app.get("/menu/{item_id}", response_model=MenuItemPublic)
def read_item(item_id: int):
    return ITEMS[item_id]

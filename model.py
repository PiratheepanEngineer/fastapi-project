from pydantic import BaseModel, Field


class OrderItem(BaseModel):
    name: str
    quantity: int = Field(ge=1, le=20)

class Customer(BaseModel):
    name: str = Field(min_length=2)
    phone: str | None = None

class Order(BaseModel):
    customer: Customer
    items: list[OrderItem]
    pickup_time: str = "as soon as possible"
    note: str | None = None

class CustomerIn(BaseModel):
    name: str
    email: str
    password: str = Field(min_length=8)

class CustomerOut(BaseModel):
    id: int
    name: str
    email: str

class MenuItem(BaseModel):
    id: int
    name: str
    price: float
    cost: float


class MenuItemPublic(BaseModel):
    id: int
    name: str
    price: float
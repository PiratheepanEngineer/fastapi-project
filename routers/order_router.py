from fastapi import APIRouter

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.get("/")
def get_orders():
    return {"message": "Get all orders"}

@router.post("/")
def create_order():
    return {"message": "Order created"}
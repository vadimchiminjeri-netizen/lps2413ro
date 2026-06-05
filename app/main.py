from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(title="CRUD FastAPI Project")


class ItemCreate(BaseModel):
    name: str
    description: str | None = None
    price: float


class Item(ItemCreate):
    id: int


items: dict[int, Item] = {}
next_item_id = 1


@app.get("/")
def root():
    return {"message": "FastAPI CRUD project"}


@app.post("/items/", response_model=Item, status_code=201)
def create_item(item: ItemCreate):
    global next_item_id

    new_item = Item(id=next_item_id, **item.model_dump())
    items[next_item_id] = new_item
    next_item_id += 1
    return new_item


@app.get("/items/", response_model=list[Item])
def list_items():
    return list(items.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    return items[item_id]


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: ItemCreate):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    updated_item = Item(id=item_id, **item.model_dump())
    items[item_id] = updated_item
    return updated_item


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    deleted_item = items.pop(item_id)
    return {"message": "Item deleted", "item": deleted_item}

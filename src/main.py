from fastapi import FastAPI, HTTPException

app = FastAPI()

items = [
    {"id": 1, "description": "laptop", "amount": 1000},
    {"id": 2, "description": "phone", "amount": 500},
    {"id": 3, "description": "tablet", "amount": 3000},
]


@app.post("/items", status_code=201)
async def create_item(item: dict):
    items.append(item)
    return item


@app.get("/items", status_code=200)
async def get_items():
    return items


@app.get("/items/{item_id}", status_code=200)
async def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@app.put("/items/{item_id}", status_code=200)
async def update_item(item_id: int, updated_item: dict):
    for index, item in enumerate(items):
        if item["id"] == item_id:
            items[index] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Item not found")


@app.delete("/items/{item_id}", status_code=204)
async def delete_item(item_id: int):
    for index, item in enumerate(items):
        if item["id"] == item_id:
            del items[index]
            return
    raise HTTPException(status_code=404, detail="Item not found")

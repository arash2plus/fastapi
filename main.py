from fastapi import FastAPI, HTTPException

from schema import CostModel

app = FastAPI()


costs = [
    {"id": 1, "description": "mac book", "amount": 2500},
    {"id": 2, "description": "tablet", "amount": 3000},
    {"id": 3, "description": "tablet", "amount": 1450},
]


@app.get("/costs")
async def get_costs():
    return costs


@app.get("/costs/{cost_id}")
async def get_cost(cost_id: int):
    for cost in costs:
        if cost["id"] == cost_id:
            return cost
    raise HTTPException(status_code=404, detail="Cost not found")


@app.post("/costs")
async def create_cost(cost: CostModel):
    costs.append(cost.model_dump())
    return costs


@app.put("/costs/{cost_id}")
async def update_cost(cost_id: int, updated_cost: CostModel):
    for index, cost in enumerate(costs):
        if cost["id"] == cost_id:
            costs[index] = updated_cost.model_dump()
            return costs[index]
    raise HTTPException(status_code=404, detail="Cost not found")


@app.delete("/costs/{cost_id}")
async def delete_cost(cost_id: int):
    for index, cost in enumerate(costs):
        if cost["id"] == cost_id:
            deleted_cost = costs.pop(index)
            return deleted_cost
    raise HTTPException(status_code=404, detail="Cost not found")

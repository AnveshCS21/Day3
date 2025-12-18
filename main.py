from fastapi import FastAPI
from bson import ObjectId
from database import developers_collection
from models import Developer

app = FastAPI()

# Helper function
def developer_helper(dev):
    return {
        "id": str(dev["_id"]),
        "name": dev["name"],
        "role": dev["role"]
    }

# 1️⃣ Get all developers
@app.get("/developers")
def get_developers():
    devs = developers_collection.find()
    return [developer_helper(d) for d in devs]

# 2️⃣ Search by role
@app.get("/developers/search")
def search_developer(role: str):
    devs = developers_collection.find(
        {"role": {"$regex": role, "$options": "i"}}
    )
    return [developer_helper(d) for d in devs]

# 3️⃣ Create developer
@app.post("/developers")
def create_developer(dev: Developer):
    result = developers_collection.insert_one(dev.dict())
    return {
        "message": "Developer created",
        "id": str(result.inserted_id)
    }

# 4️⃣ Update developer
@app.put("/developers/{dev_id}")
def update_developer(dev_id: str, dev: Developer):
    developers_collection.update_one(
        {"_id": ObjectId(dev_id)},
        {"$set": dev.dict()}
    )
    return {"message": "Developer updated"}

# 5️⃣ Delete developer
@app.delete("/developers/{dev_id}")
def delete_developer(dev_id: str):
    developers_collection.delete_one(
        {"_id": ObjectId(dev_id)}
    )
    return {"message": "Developer deleted"}

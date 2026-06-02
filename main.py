from fastapi import FastAPI, HTTPException
from schema import MongoDBSchema
from config import collection
from bson import ObjectId

app = FastAPI()


# CREATE
@app.post('/mongodb_create', status_code=201)
def create_user(user: MongoDBSchema):
    data = user.model_dump()

    response = collection.insert_one(data)

    return {
        "message": "User created successfully",
        "id": str(response.inserted_id)
    }


# READ ALL
@app.get('/mongodb_retrieve', status_code=200)
def retrieve_all():
    data = collection.find()

    return [
        {
            "id": str(i["_id"]),
            "user_id": i.get("user_id"),
            "bio": i.get("bio")
        }
        for i in data
    ]


# UPDATE
@app.put('/mongodb_update/{user_id}', status_code=200)
def update(user_id: str, bio: str):

    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid User ID"
        )

    result = collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"bio": bio}}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "Updated successfully"
    }


# DELETE
@app.delete('/mongodb_delete/{user_id}', status_code=200)
def delete(user_id: str):

    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid User ID"
        )

    result = collection.delete_one(
        {"_id": ObjectId(user_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "Deleted successfully"
    }
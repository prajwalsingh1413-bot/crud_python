from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from schema import MongoDBSchema
from config import collection

from bson import ObjectId

app = FastAPI()


# ==================================
# GLOBAL EXCEPTION HANDLER
# ==================================

@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request,
    exc: HTTPException
):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(
    request: Request,
    exc: Exception
):

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal Server Error",
            "error": str(exc)
        }
    )


# ==================================
# CREATE USER
# ==================================

@app.post("/mongodb_create", status_code=201)
def create_user(user: MongoDBSchema):

    try:

        data = user.model_dump()

        result = collection.insert_one(data)

        return {
            "success": True,
            "message": "User Created Successfully",
            "id": str(result.inserted_id)
        }

    except Exception as e:
        raise e


# ==================================
# GET ALL USERS
# ==================================

@app.get("/mongodb_retrieve", status_code=200)
def get_users():

    try:

        users = collection.find()

        return [
            {
                "id": str(user["_id"]),
                "user_id": user["user_id"],
                "bio": user["bio"],
                "interests": user["interests"],
                "social_link": user["social_link"]
            }
            for user in users
        ]

    except Exception as e:
        raise e


# ==================================
# UPDATE USER BIO
# ==================================

@app.put("/mongodb_update/{user_id}", status_code=200)
def update_user(user_id: str, bio: str):

    try:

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
                detail="User Not Found"
            )

        return {
            "success": True,
            "message": "User Updated Successfully"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise e


# ==================================
# DELETE USER
# ==================================

@app.delete("/mongodb_delete/{user_id}", status_code=200)
def delete_user(user_id: str):

    try:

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
                detail="User Not Found"
            )

        return {
            "success": True,
            "message": "User Deleted Successfully"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise e
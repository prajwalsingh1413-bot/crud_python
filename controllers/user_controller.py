from fastapi import HTTPException
from bson import ObjectId

from models.user_model import (
    create_user,
    get_users,
    update_user,
    delete_user
)


def create_user_controller(user):

    data = user.model_dump()

    result = create_user(data)

    return {
        "success": True,
        "message": "User Created Successfully",
        "id": str(result.inserted_id)
    }


def get_users_controller():

    users = get_users()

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


def update_user_controller(user_id, bio):

    if not ObjectId.is_valid(user_id):

        raise HTTPException(
            status_code=400,
            detail="Invalid User ID"
        )

    result = update_user(user_id, bio)

    if result.matched_count == 0:

        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    return {
        "success": True,
        "message": "User Updated Successfully"
    }


def delete_user_controller(user_id):

    if not ObjectId.is_valid(user_id):

        raise HTTPException(
            status_code=400,
            detail="Invalid User ID"
        )

    result = delete_user(user_id)

    if result.deleted_count == 0:

        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    return {
        "success": True,
        "message": "User Deleted Successfully"
    }
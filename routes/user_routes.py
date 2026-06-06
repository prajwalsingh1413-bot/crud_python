from fastapi import APIRouter

from schemas.user_schema import MongoDBSchema

from controllers.user_controller import (
    create_user_controller,
    get_users_controller,
    update_user_controller,
    delete_user_controller
)

router = APIRouter()


@router.post("/mongodb_create", status_code=201)
def create_user(user: MongoDBSchema):

    return create_user_controller(user)


@router.get("/mongodb_retrieve", status_code=200)
def get_users():

    return get_users_controller()


@router.put("/mongodb_update/{user_id}", status_code=200)
def update_user(user_id: str, bio: str):

    return update_user_controller(
        user_id,
        bio
    )


@router.delete("/mongodb_delete/{user_id}", status_code=200)
def delete_user(user_id: str):

    return delete_user_controller(user_id)
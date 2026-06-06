from config.database import collection
from bson import ObjectId


def create_user(data):
    return collection.insert_one(data)


def get_users():
    return collection.find()


def update_user(user_id, bio):

    return collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"bio": bio}}
    )


def delete_user(user_id):

    return collection.delete_one(
        {"_id": ObjectId(user_id)}
    )
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv
import os

load_dotenv()

uri = os.getenv("MONGO_URI")

try:

    client = MongoClient(
        uri,
        server_api=ServerApi("1")
    )

    client.admin.command("ping")

    print("MongoDB Connected Successfully")

    db = client["abhiram"]

    collection = db["user"]

except Exception as e:

    print("MongoDB Connection Failed")
    print(e)
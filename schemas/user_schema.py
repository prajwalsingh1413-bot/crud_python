from pydantic import BaseModel
from typing import List, Dict


class MongoDBSchema(BaseModel):

    user_id: int

    bio: str

    interests: List[str]

    social_link: Dict[str, str]
from pydantic import BaseModel, Field
from typing import List, Dict


class MongoDBSchema(BaseModel):

    user_id: int

    bio: str = Field(
        example="Backend Developer"
    )

    interests: List[str] = Field(
        example=["Python", "FastAPI"]
    )

    social_link: Dict[str, str] = Field(
        example={
            "github": "github.com/abc"
        }
    )
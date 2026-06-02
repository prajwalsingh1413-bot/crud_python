# data validation 

from pydantic import BaseModel,Field
from typing import List,Dict,Annotated


class MongoDBSchema(BaseModel):
    userr_id:int
    bio : Annotated[str,Field(example='sdcnk idsknc')]
    interests: Annotated[List[str],Field(examples={'LLM'})]
    social_link : Annotated[Dict[str,str],Field(example={"github.":"dvn dkjvn"})]
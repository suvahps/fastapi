# Define the structure of the expected JSON body
from pydantic import BaseModel



class Numbers(BaseModel):
    a: int
    b: int
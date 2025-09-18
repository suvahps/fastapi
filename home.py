from fastapi import FastAPI
api=FastAPI(
)
 
from type import Numbers

@api.get("/")
def fun():
    return "iam that iam"
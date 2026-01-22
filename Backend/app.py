# importing necessary libraries
from fastapi import FastAPI
from pydantic import BaseModel

# creating an instance of the FastAPI
app = FastAPI()

# Defining a Pydantic model (data schema) for the request body
class InputData(BaseModel):
    value : str

# Defining a basic endpoint
@app.get("/")
def func():
    return {
        "message": "My first FastAPI code!"
    }

# Defining another endpoint with a query parameter
@app.get("/greet/{name}")
def greet(name : str):
    return {
        "greeting": f"Welcome to FastAPI, {name}!"
    }


@app.post("/submitContent")
def submitContent(content : InputData):
    return {"received content" : content.value}
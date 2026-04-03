from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "status" : "Online",
        "message" : "Let's Go!!!"
    }

@app.get("/shoutout/{name}")
def shoutout(name: str):
    return {
        "message" : f"Hey, {name}\nHow are you doing?"
    }

@app.get("/multiply/{num1}/{num2}")
def multiply(num1: int, num2: int):
    return {
        "message" : f"Result of Multiplication = {num1*num2}"
    }
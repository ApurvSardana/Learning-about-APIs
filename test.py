from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()
visitors = []

@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
        <html>
        <head><title>Learning APIs</title></head>
        <body>
            <h1>I'm so dumb, I don't even know APIs</h1>

            <hr>
            <h3>Experience the magic:</h3>
            <form action="/add-visitor-form" method="get">
                <input type="text" name="name" placeholder="">
                <button type="submit">Sign Log</button>
            </form>
        </body>
        </html>
    """

@app.get("/add-visitor-form", response_class=HTMLResponse)
def add_to_visitors(name: str):
    visitors.append(name)

    return """
        <html>
        <head><title>Learning APIs</title></head>
        <body>
            <h1>Enter the Secret Code</h1>

            <hr>
            <form action="/check-admin" method="get">
                <input type="text" name="password" placeholder="">
                <button type="submit">Submit</button>
            </form>
        </body>
        </html>
    """

@app.get("/check-admin", response_class=HTMLResponse)
def check_admin(password: str):
    if password == "NoWay!":
        return f"<h1>Access Granted</h1><p>Visitors: {visitors}</p>"
    
    else:
        return f"<h1>You don't know the password, sweetheart! Bye!</h1>"
    

# @app.get("/shoutout/{name}")
# def shoutout(name: str):
#     return {
#         "message" : f"Hey, {name}\nHow are you doing?"
#     }

# @app.get("/multiply/{num1}/{num2}")
# def multiply(num1: int, num2: int):
#     return {
#         "message" : f"Result of Multiplication = {num1*num2}"
#     }
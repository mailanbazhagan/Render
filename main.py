from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI app is running 🚀"}

@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}

@app.get("/calc")
def calculate(a: float, b: float, op: str):
    if op == "add":
        return {"result": a + b}
    elif op == "sub":
        return {"result": a - b}
    elif op == "mul":
        return {"result": a * b}
    elif op == "div":
        if b == 0:
            return {"error": "Division by zero"}
        return {"result": a / b}
    return {"error": "Invalid operation"}

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Service")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/fibonacci/{n}")
def fibonacci(n: int):
    if n < 0 or n > 1000:
        raise HTTPException(400, "n must be 0..1000")
    a,b=0,1
    for _ in range(n):
        a,b=b,a+b
    return {"n": n, "value": a}

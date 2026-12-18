
from fastapi import FastAPI, HTTPException
 
@app.get("/price/{item}")
def price(item: str):
    if item not in PRICES:
        raise HTTPException(
            status_code=404,
            detail=f"We do not sell {item}")
 
    return {"item": item, "price": PRICES[item]}


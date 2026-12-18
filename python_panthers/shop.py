prices = {"chai": 80, "coffee": 150,
          "paratha": 120}

print(prices["chai"])
print(prices["lassi"])
print("Thank you, come again")

from fastapi import FastAPI

app = FastAPI()

prices = {
    "chai": 50,
    "samosa": 30,
    "biryani": 250,
}

@app.get("/price/{item}")
def price(item: str):
    return {"item": item, "price": prices[item]}

from fastapi import FastAPI

app = FastAPI()

prices = {
    "chai": 50,
    "samosa": 30,
    "biryani": 250,
}

@app.get("/price/{item}")
def price(item: str):
    return {"item": item, "price": prices[item]}


from fastapi import FastAPI

app = FastAPI()

prices = {
    "chai": 50,
    "samosa": 30,
    "biryani": 250,
}

@app.get("/price/{item}")
def price(item: str):
    return {"item": item, "price": prices[item]}


from fastapi import FastAPI, HTTPException
 
@app.get("/price/{item}")
def price(item: str):
    if item not in PRICES:
        raise HTTPException(
            status_code=404,
            detail=f"We do not sell {item}")
 
    return {"item": item, "price": PRICES[item]}

from fastapi import FastAPI, HTTPException
 
@app.get("/price/{item}")
def price(item: str):
    if item not in PRICES:
        raise HTTPException(
            status_code=404,
            detail=f"We do not sell {item}")
 
    return {"item": item, "price": PRICES[item]}


from fastapi import FastAPI

app = FastAPI()

PRICES ={
    "Chai":120,
    "coffe":150,
    "paratha": 160,
}
PRICES = {"chai": 80, "coffee": 150}
 
 
@app.get("/price/{item}")
def price(item: str):
    return {"item": item, "price": PRICES[item]}
 
# anyone on the network can call this

@app.get("/")
def home():
    return {"message": "Python Panthers API chal rahi hai"}
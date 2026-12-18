prices = {"chai": 80, "coffee": 150}
 
for item in ["chai", "lassi", "coffee"]:
    try:
        price = prices[item]
    except KeyError:
        print(f"{item}: not on the menu")
    else:
        print(f"{item}: {price} rupees")
    finally:
        print(f"  (asked about {item})")


prices = {"chai": 80, "coffee": 150,
          "paratha": 120}

try:
    print(prices["lassi"])
except KeyError:
    print("Sorry, we do not sell lassi")

print("Thank you, come again")


def change_due(paid, bill):
    """Return the change owed."""

    if paid < bill:
        raise ValueError(
            f"Paid {paid} but the bill is {bill}")

    return paid - bill


print(change_due(500, 320))
print(change_due(100, 320))

class ShopError(Exception):
    """Base class for this shop's errors."""
 
 
class OutOfStockError(ShopError):
    """Raised when an item is finished."""
 
    def __init__(self, item):
        super().__init__(f"{item} is finished")
        self.item = item
 
 
try:
    raise OutOfStockError("paratha")
except ShopError as error:
    print("Caught:", error)
    print("The item was:", error.item)
    

order = {"item": "paratha", "qty": 2}

print(order.get("qty", 1))
print(order.get("extras", {}))
print(order.get("extras", {})
           .get("chutney", "none"))
print(order.get("extras"))

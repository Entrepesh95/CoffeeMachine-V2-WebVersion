class CoffeeMaker:
    def __init__(self):
        self.resources = {
            "water": 300,
            "milk": 200,
            "coffee": 100,
        }

    def report(self):
        """Return the resources as data"""
        return dict(self.resources)

    def is_resource_sufficient(self, drink):
        """Check if we can make the drink. it returns BOTH the answer and the reason, so the website can
                decide how to show it. Returns {"ok": bool, "missing": name|None}."""
        for item in drink.ingredients:
            if drink.ingredients[item] > self.resources[item]:
                return {"ok": False, "missing": item}
        return {"ok": True, "missing": None}

    def make_coffee(self, order):
        """Deduct the ingredients and return a message string."""
        for item in order.ingredients:
            self.resources[item] -= order.ingredients[item]
        return f"Here is your {order.name} ☕ Enjoy!"

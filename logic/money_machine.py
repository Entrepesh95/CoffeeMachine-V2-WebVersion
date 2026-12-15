class MoneyMachine:

    CURRENCY = "$"

    
    COIN_VALUES = {
        "quarters": 0.25,
        "dimes": 0.10,
        "nickles": 0.05,
        "pennies": 0.01,
    }

    def __init__(self):
        self.profit = 0

    def report(self):
        """Return profit as data instead of print()ing it."""
        return {"profit": round(self.profit, 2)}

    def make_payment(self, cost, money_received):
        """Returns True when payment is accepted, or False if insufficient.."""
        if money_received >= cost:
            change = round(money_received - cost, 2)
            self.profit += cost
            return {"success": True, "change": change}
        return {"success": False, "change": 0}

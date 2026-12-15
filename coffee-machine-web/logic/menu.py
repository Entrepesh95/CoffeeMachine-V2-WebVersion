class MenuItem:
    """Models each Menu Item."""
    def __init__(self, name, water, milk, coffee, cost):
        self.name = name
        self.cost = cost
        self.ingredients = {
            "water": water,
            "milk": milk,
            "coffee": coffee,
        }


class Menu:
    """Models the Menu with drinks."""
    def __init__(self):
        self.menu = [
            MenuItem(name="latte", water=200, milk=150, coffee=24, cost=2.5),
            MenuItem(name="espresso", water=50, milk=0, coffee=18, cost=1.5),
            MenuItem(name="cappuccino", water=250, milk=50, coffee=24, cost=3),
        ]

    def find_drink(self, order_name):
        """Searches the menu for a drink by name. Returns the item, or None."""
        for item in self.menu:
            if item.name == order_name:
                return item
        return None

    def get_menu_data(self):
        """returns the menu as plain data, sent as JSON (a list of dicts) so the website
        can draw a button for each drink."""
        return [
            {"name": item.name, "cost": item.cost, "ingredients": item.ingredients}
            for item in self.menu
        ]

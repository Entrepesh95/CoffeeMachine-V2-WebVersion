from flask import Flask, render_template, jsonify, request

from logic.menu import Menu
from logic.coffee_maker import CoffeeMaker
from logic.money_machine import MoneyMachine

app = Flask(__name__)


menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()


@app.route("/")
def home():
    """Serve the single page (the actual cofee machine)."""
    return render_template("index.html")


@app.route("/api/menu")
def api_menu():
    """Give the front-end the drinks (to draw buttons) and the coin values."""
    return jsonify({
        "drinks": menu.get_menu_data(),
        "coins": MoneyMachine.COIN_VALUES,
        "currency": MoneyMachine.CURRENCY,
    })


@app.route("/api/status")
def api_status():
    """Current resources + profit — for the little readout on the screen of the coffee machine."""
    return jsonify({
        "resources": coffee_maker.report(),
        "profit": money_machine.report()["profit"],
    })


@app.route("/api/order", methods=["POST"])
def api_order():
    """The main event. Browser sends then we check if the current drink is available, then follow a sequence as a machine does"""
    data = request.get_json(silent=True) or {}
    drink_name = data.get("drink")
    money_received = float(data.get("money", 0))

    #find the drink
    drink = menu.find_drink(drink_name)
    if drink is None:
        return jsonify({"success": False, "message": "That item is not available."}), 400

    #check resources
    check = coffee_maker.is_resource_sufficient(drink)
    if not check["ok"]:
        return jsonify({
            "success": False,
            "message": f"Sorry, there is not enough {check['missing']}.",
        })

    # check payment
    payment = money_machine.make_payment(drink.cost, money_received)
    if not payment["success"]:
        return jsonify({
            "success": False,
            "message": "Sorry, that's not enough money. Coins refunded.",
        })

    # all good — make it
    message = coffee_maker.make_coffee(drink)
    return jsonify({
        "success": True,
        "message": message,
        "change": payment["change"],
        "resources": coffee_maker.report(),
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)

# V2 — Coffee Machine (Web App version)

A browser version of the classic Python OOP coffee machine. The original ran in
the terminal; this wraps the same logic in a Flask web app with an interactive
front-end styled to look like a real coffee machine — the black screen on the
machine photo becomes a working touch menu where you pick a drink, insert coins,
and brew.

## main page
![front page](https://github.com/Entrepesh95/CoffeeMachine-V2-WebVersion/blob/main/coffe%20machine%20front.png)

## Options page
![coffee options](https://github.com/Entrepesh95/CoffeeMachine-V2-WebVersion/blob/main/cofee-making.png)

## What it does
- Shows the drinks menu on the machine's screen
- Insert coins (quarters/dimes/nickels/pennies) — the total updates live
- Brew a drink: the server checks ingredients and payment, "makes" it, and returns change
- Live status readout of remaining water / milk / coffee

## Tech stack
- **Backend:** Python, Flask (a small REST API)
- **Frontend:** HTML, CSS, JavaScript (`fetch`)
- **Logic:** the original OOP classes (Menu, CoffeeMaker, MoneyMachine), refactored
  to return data instead of using `input()`/`print()` so they work over the web


## Running it locally
```bash
pip install -r requirements.txt
python app.py
```
Then open http://localhost:5000

## What I learned
Turning a terminal program into a web app: separating logic from input/output so
the same classes can be driven by a browser, building a small REST API in Flask
(`/api/menu`, `/api/status`, `/api/order`), and connecting a JavaScript front-end
to it with `fetch`.

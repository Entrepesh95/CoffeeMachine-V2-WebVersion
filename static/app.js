const cups = { espresso: "☕", latte: "🥛", cappuccino: "☕" }; 

let currency = "$";
let selectedDrink = null;   
let inserted = 0;           

// creating a shorcut for each element
const el = (id) => document.getElementById(id);
const views = { menu: el("view-menu"), pay: el("view-pay"), result: el("view-result") };

function showView(name) {
    Object.values(views).forEach(v => v.classList.add("hidden"));
    views[name].classList.remove("hidden");
}

//load the menu and the coins
async function init() {
    const res = await fetch("/api/menu");
    const data = await res.json();
    currency = data.currency;

    // draw a tile for each drink
    const grid = el("drink-grid");
    grid.innerHTML = "";
    data.drinks.forEach(drink => {
        const tile = document.createElement("div");
        tile.className = "tile";
        tile.innerHTML = `
            <div class="cup">${cups[drink.name] || "☕"}</div>
            <div class="name">${drink.name}</div>
            <div class="price">${currency}${drink.cost.toFixed(2)}</div>`;
        tile.addEventListener("click", () => selectDrink(drink));
        grid.appendChild(tile);
    });

    // draw a button for each coin type
    const coinsBox = el("coins");
    coinsBox.innerHTML = "";
    Object.entries(data.coins).forEach(([name, value]) => {
        const b = document.createElement("button");
        b.className = "coin";
        b.textContent = `${name} (${currency}${value.toFixed(2)})`;
        b.addEventListener("click", () => addCoin(value));
        coinsBox.appendChild(b);
    });

    refreshStatus();
}

//pick a drink, go to the pay screen
function selectDrink(drink) {
    selectedDrink = drink;
    inserted = 0;
    el("pay-drink").textContent = drink.name;
    el("pay-cost").textContent = `${currency}${drink.cost.toFixed(2)}`;
    el("inserted").textContent = `${currency}0.00`;
    showView("pay");
}

function addCoin(value) {
    inserted = Math.round((inserted + value) * 100) / 100;
    el("inserted").textContent = `${currency}${inserted.toFixed(2)}`;
}

//send the order to the server
async function brew() {
    const res = await fetch("/api/order", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ drink: selectedDrink.name, money: inserted }),
    });
    const data = await res.json();

    const msg = el("result-msg");
    showView("result");

    if (data.success) {
        msg.className = "result-msg ok brewing";
        msg.textContent = "Brewing";
        setTimeout(() => {
            msg.classList.remove("brewing");
            msg.textContent = `${data.message}  Change: ${currency}${data.change.toFixed(2)}`;
            refreshStatus();
            setTimeout(backToMenu, 2600);
        }, 1800);
    } else {
        msg.className = "result-msg error";
        msg.textContent = data.message;
        setTimeout(backToMenu, 2600);
    }
}

//goes back to the main menu
function backToMenu() {
    selectedDrink = null;
    inserted = 0;
    showView("menu");
}

// status for resoruces (water / milk / coffee) 
async function refreshStatus() {
    const res = await fetch("/api/status");
    const { resources } = await res.json();
    el("status").innerHTML =
        `💧${resources.water} &nbsp; 🥛${resources.milk} &nbsp; ☕${resources.coffee}`;
}

// connecting the functions to the buttons
el("btn-brew").addEventListener("click", brew);
el("btn-cancel").addEventListener("click", backToMenu);
init();

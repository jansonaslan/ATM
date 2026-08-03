from flask import Flask, flash, redirect, render_template, request, session, url_for

from services.atm_service import ATMService
from utils.currency import format_rupiah
from utils.validator import validate_pin

app = Flask(__name__)
app.secret_key = "atm-secret-key"
app.jinja_env.filters["rupiah"] = format_rupiah


def get_service():
    atm = ATMService()
    atm.current_user = session["user"]
    return atm


@app.route("/")
def index():
    if "user" in session:
        return redirect(url_for("menu"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form["name"]
        pin = request.form["pin"]
        if not validate_pin(pin):
            flash("PIN must be 4 digits", "error")
            return render_template("login.html")
        atm = ATMService()
        msg = atm.login(name, pin)
        if "Welcome" in msg:
            session["user"] = name
            flash(msg, "success")
            return redirect(url_for("menu"))
        flash(msg, "error")
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        pin = request.form["pin"]
        if not validate_pin(pin):
            flash("PIN must be 4 digits", "error")
            return render_template("register.html")
        atm = ATMService()
        msg = atm.register(name, pin)
        if "created" in msg:
            flash(msg, "success")
            return redirect(url_for("login"))
        flash(msg, "error")
    return render_template("register.html")


@app.route("/menu")
def menu():
    if "user" not in session:
        return redirect(url_for("login"))
    atm = get_service()
    return render_template(
        "menu.html",
        user=session["user"],
        balance=atm.check_balance(),
    )


@app.route("/deposit", methods=["POST"])
def deposit():
    if "user" not in session:
        return redirect(url_for("login"))
    amount = request.form.get("amount", type=float)
    if amount is None or amount <= 0:
        flash("Enter a valid amount", "error")
        return redirect(url_for("menu"))
    atm = get_service()
    result = atm.deposit(amount)
    flash(result, "success")
    return redirect(url_for("menu"))


@app.route("/withdraw", methods=["POST"])
def withdraw():
    if "user" not in session:
        return redirect(url_for("login"))
    amount = request.form.get("amount", type=float)
    if amount is None or amount <= 0:
        flash("Enter a valid amount", "error")
        return redirect(url_for("menu"))
    atm = get_service()
    result = atm.withdraw(amount)
    if "Insufficient" in result:
        flash(result, "error")
    else:
        flash(result, "success")
    return redirect(url_for("menu"))


@app.route("/history")
def history():
    if "user" not in session:
        return redirect(url_for("login"))
    transactions = get_service().get_transactions()
    return render_template("history.html", transactions=transactions)


@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out. Data saved.", "success")
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)

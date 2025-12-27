from flask import Flask, jsonify, request

app = Flask(__name__)

# -------------------------
# TEMP STORAGE (NO DB YET)
# -------------------------
transactions = []   # list of all income & expense records


# -------------------------
# HEALTH CHECK
# -------------------------
@app.route("/", methods=["GET"])
def home():
    return "Backend is running"


# -------------------------
# ADD TRANSACTION API
# -------------------------
@app.route("/api/transaction", methods=["POST"])
def add_transaction():
    data = request.get_json()

    t_type = data.get("type")      # income or expense
    amount = data.get("amount")    # number
    category = data.get("category")
    note = data.get("note", "")

    # basic validation
    if t_type not in ["income", "expense"]:
        return jsonify({"error": "type must be income or expense"}), 400

    transaction = {
        "type": t_type,
        "amount": amount,
        "category": category,
        "note": note
    }

    transactions.append(transaction)

    return jsonify({
        "status": "success",
        "message": "Transaction added",
        "transaction": transaction
    })


# -------------------------
# SUMMARY API (ACCOUNTING)
# -------------------------
@app.route("/api/summary", methods=["GET"])
def summary():
    total_income = 0
    total_expense = 0

    for t in transactions:
        if t["type"] == "income":
            total_income += t["amount"]
        elif t["type"] == "expense":
            total_expense += t["amount"]

    balance = total_income - total_expense

    return jsonify({
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance
    })


if __name__ == "__main__":
    app.run(debug=True)
   

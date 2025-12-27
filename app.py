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

# -------------------------
# AI QUESTION ANSWER API
# -------------------------
@app.route("/api/ask-ai", methods=["POST"])
def ask_ai():
    data = request.get_json()
    question = data.get("question", "").lower()

    total_income = 0
    total_expense = 0

    for t in transactions:
        if t["type"] == "income":
            total_income += t["amount"]
        elif t["type"] == "expense":
            total_expense += t["amount"]

    balance = total_income - total_expense

    # Category-wise expense
    category_expense = {}
    for t in transactions:
        if t["type"] == "expense":
            cat = t["category"]
            category_expense[cat] = category_expense.get(cat, 0) + t["amount"]

    # AI logic
    if "income" in question:
        answer = f"Your total income is ₹{total_income}"

    elif "expense" in question and "category" in question:
        answer = f"Your expenses by category are: {category_expense}"

    elif "expense" in question or "spend" in question:
        answer = f"Your total expense is ₹{total_expense}"

    elif "balance" in question or "left" in question:
        answer = f"Your current balance is ₹{balance}"

    elif "highest" in question or "most" in question:
        if category_expense:
            max_cat = max(category_expense, key=category_expense.get)
            answer = f"You spent the most on {max_cat}: ₹{category_expense[max_cat]}"
        else:
            answer = "No expense data available yet."

    elif "tax" in question:
        estimated_tax = total_income * 0.05
        answer = f"Estimated tax (5%) is ₹{estimated_tax}"

    else:
        answer = (
            "I can help with:\n"
            "- income\n"
            "- total expense\n"
            "- category-wise expense\n"
            "- highest spending category\n"
            "- balance\n"
            "- tax estimate"
        )

    return jsonify({
        "question": question,
        "answer": answer
    })

if __name__ == "__main__":
    app.run(debug=True)

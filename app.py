from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-key-for-your-own-project"

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "wastevalue.db"

# Sample rates for academic demonstration only; not live market prices.
WASTE_RATES = {
    "Plastic": 12,
    "Paper": 8,
    "Metal": 35,
    "Glass": 4,
    "Organic": 2,
    "E-waste": 50
}

WASTE_TIPS = {
    "Plastic": "Keep plastic clean and separate by type. Send it to an appropriate recycling collection point.",
    "Paper": "Keep paper dry and separate cardboard from other paper before recycling.",
    "Metal": "Separate metal items by type and contact a suitable scrap or recycling collection service.",
    "Glass": "Keep glass separate and handle it carefully. Use an appropriate glass recycling collection point.",
    "Organic": "Suitable fruit and vegetable waste can be separated for composting.",
    "E-waste": "Do not mix electronic waste with household waste. Give it to an authorised e-waste collection centre."
}

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS waste_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_name TEXT NOT NULL,
                waste_type TEXT NOT NULL,
                quantity REAL NOT NULL,
                estimated_value REAL NOT NULL,
                recommendation TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        db.commit()

@app.route("/")
def home():
    with get_db() as db:
        total_records = db.execute(
            "SELECT COUNT(*) FROM waste_records"
        ).fetchone()[0]
        total_quantity = db.execute(
            "SELECT COALESCE(SUM(quantity), 0) FROM waste_records"
        ).fetchone()[0]
        total_value = db.execute(
            "SELECT COALESCE(SUM(estimated_value), 0) FROM waste_records"
        ).fetchone()[0]

    return render_template(
        "index.html",
        total_records=total_records,
        total_quantity=total_quantity,
        total_value=total_value
    )

@app.route("/add", methods=["GET", "POST"])
def add_waste():
    if request.method == "POST":
        business_name = request.form.get("business_name", "").strip()
        waste_type = request.form.get("waste_type", "").strip()
        quantity_text = request.form.get("quantity", "").strip()

        if not business_name:
            flash("Please enter the business or organisation name.", "error")
            return redirect(url_for("add_waste"))

        if waste_type not in WASTE_RATES:
            flash("Please select a valid waste category.", "error")
            return redirect(url_for("add_waste"))

        try:
            quantity = float(quantity_text)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            flash("Quantity must be a number greater than zero.", "error")
            return redirect(url_for("add_waste"))

        estimated_value = quantity * WASTE_RATES[waste_type]
        recommendation = WASTE_TIPS[waste_type]
        created_at = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        with get_db() as db:
            db.execute("""
                INSERT INTO waste_records
                (business_name, waste_type, quantity, estimated_value,
                 recommendation, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                business_name, waste_type, quantity, estimated_value,
                recommendation, created_at
            ))
            db.commit()

        flash("Waste record saved successfully!", "success")
        return redirect(url_for("records"))

    return render_template(
        "add.html",
        waste_types=list(WASTE_RATES.keys()),
        rates=WASTE_RATES
    )

@app.route("/records")
def records():
    with get_db() as db:
        all_records = db.execute(
            "SELECT * FROM waste_records ORDER BY id DESC"
        ).fetchall()
    return render_template("records.html", records=all_records)

@app.route("/delete/<int:record_id>", methods=["POST"])
def delete_record(record_id):
    with get_db() as db:
        db.execute("DELETE FROM waste_records WHERE id = ?", (record_id,))
        db.commit()
    flash("Record deleted.", "success")
    return redirect(url_for("records"))

@app.route("/dashboard")
def dashboard():
    with get_db() as db:
        summary = db.execute("""
            SELECT waste_type,
                   COUNT(*) AS record_count,
                   SUM(quantity) AS total_quantity,
                   SUM(estimated_value) AS total_value
            FROM waste_records
            GROUP BY waste_type
            ORDER BY waste_type
        """).fetchall()

    return render_template("dashboard.html", summary=summary)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)

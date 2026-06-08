from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import pickle

app = Flask(__name__)

# Load model + columns
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    # Collect form data
    form_data = {
        "Income": float(request.form["income"]),
        "Co_Income": float(request.form["co_income"]),
        "LoanAmount": float(request.form["loan_amount"]),
        "CreditHistory": float(request.form["credit_history"]),
        "PropertyArea": float(request.form["property_area"]),
        "Status": request.form["status"]
    }

    # Convert to DataFrame
    input_df = pd.DataFrame([form_data])

    # One-hot encode categorical variables (Status)
    input_df = pd.get_dummies(input_df)

    # Reindex to match training columns
    input_df = input_df.reindex(columns=columns, fill_value=0)

    prediction = model.predict(input_df)[0]

    if prediction == 1:
        result = "✅ Loan Approved"
    else:
        result = "❌ Loan Rejected"

    return render_template("index.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)
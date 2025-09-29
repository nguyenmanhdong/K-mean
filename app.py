from flask import Flask, render_template, request
import joblib
import pandas as pd
import numpy as np

# --- Load model, scaler, encoders ---
kmeans = joblib.load("kmeans_full_features.pkl")
scaler = joblib.load("scaler_full_features.pkl")
le_gender = joblib.load("gender_encoder.pkl")
le_prof = joblib.load("profession_encoder.pkl")

# --- Load dataset gốc để tính percentiles ---
df = pd.read_csv("Customers.csv")

# --- Hàm gán nhãn Segment ---
def assign_segment(row):
    income = row['Annual Income ($)']
    spending = row['Spending Score (1-100)']

    # tính percentile từ dataset gốc
    income_33 = np.percentile(df['Annual Income ($)'], 33)
    income_66 = np.percentile(df['Annual Income ($)'], 66)
    spending_33 = np.percentile(df['Spending Score (1-100)'], 33)
    spending_66 = np.percentile(df['Spending Score (1-100)'], 66)
    
    if income > income_66 and spending > spending_66:
        return "High Income - High Spending (VIP)"
    elif income > income_66 and spending < spending_33:
        return "High Income - Low Spending"
    elif income < income_33 and spending > spending_66:
        return "Low Income - High Spending"
    elif income < income_33 and spending < spending_33:
        return "Low Income - Low Spending"
    else:
        return "Middle Income - Moderate Spending"

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        # --- Lấy dữ liệu từ form ---
        gender = request.form["gender"]
        age = float(request.form["age"])
        income = float(request.form["income"])
        spending = float(request.form["spending"])
        profession = request.form["profession"]
        work_exp = float(request.form["work_exp"])
        family_size = float(request.form["family_size"])
        
        # --- Encode categorical ---
        gender_enc = le_gender.transform([gender])[0]
        profession_enc = le_prof.transform([profession])[0]
        
        # --- Tạo dataframe input ---
        df_input = pd.DataFrame([[gender_enc, age, income, spending, profession_enc, work_exp, family_size]],
                                columns=['Gender','Age','Annual Income ($)','Spending Score (1-100)',
                                         'Profession','Work Experience','Family Size'])
        
        # --- Chuẩn hóa ---
        X_scaled = scaler.transform(df_input)
        
        # --- Dự đoán cluster ---
        cluster = kmeans.predict(X_scaled)[0]
        
        # --- Gán nhãn segment ---
        df_input['Annual Income ($)'] = income
        df_input['Spending Score (1-100)'] = spending
        segment = assign_segment(df_input.iloc[0])
        
        result = {"cluster": cluster, "segment": segment}
    
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
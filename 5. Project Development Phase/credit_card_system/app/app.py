import os
import pickle
import pandas as pd
import numpy as np
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Load preprocessor and model
PREPROCESSOR_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "preprocessor.pkl")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "random_forest_model.pkl")

preprocessor = None
model = None

def load_resources():
    global preprocessor, model
    if os.path.exists(PREPROCESSOR_PATH):
        with open(PREPROCESSOR_PATH, 'rb') as f:
            preprocessor = pickle.load(f)
        print("Loaded preprocessor.")
    else:
        print(f"Preprocessor not found at {PREPROCESSOR_PATH}")
        
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
        print("Loaded model.")
    else:
        print(f"Model not found at {MODEL_PATH}")

load_resources()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/apply')
def apply():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model or not preprocessor:
        return "System error: Model or preprocessor not loaded.", 500
        
    try:
        # 1. Parse form inputs
        gender = request.form.get('CODE_GENDER', 'F')
        own_car = request.form.get('FLAG_OWN_CAR', 'N')
        own_realty = request.form.get('FLAG_OWN_REALTY', 'N')
        children = int(request.form.get('CNT_CHILDREN', 0))
        income = float(request.form.get('AMT_INCOME_TOTAL', 0.0))
        income_type = request.form.get('NAME_INCOME_TYPE', 'Working')
        education = request.form.get('NAME_EDUCATION_TYPE', 'Secondary / secondary special')
        family_status = request.form.get('NAME_FAMILY_STATUS', 'Single / not married')
        housing_type = request.form.get('NAME_HOUSING_TYPE', 'House / apartment')
        
        work_phone = int(request.form.get('FLAG_WORK_PHONE', 0))
        phone = int(request.form.get('FLAG_PHONE', 0))
        email = int(request.form.get('FLAG_EMAIL', 0))
        
        occupation = request.form.get('OCCUPATION_TYPE', 'Unknown')
        fam_members = float(request.form.get('CNT_FAM_MEMBERS', 1.0))
        age = float(request.form.get('Age', 30.0))
        
        employment_status = request.form.get('EMPLOYMENT_STATUS', 'Employed')
        if employment_status == 'Unemployed':
            is_unemployed = 1
            years_employed = 0.0
        else:
            is_unemployed = 0
            years_employed = float(request.form.get('Years_Employed', 0.0))
            
        # 2. Assemble input dictionary in feature order
        input_data = {
            'CODE_GENDER': gender,
            'FLAG_OWN_CAR': own_car,
            'FLAG_OWN_REALTY': own_realty,
            'CNT_CHILDREN': children,
            'AMT_INCOME_TOTAL': income,
            'NAME_INCOME_TYPE': income_type,
            'NAME_EDUCATION_TYPE': education,
            'NAME_FAMILY_STATUS': family_status,
            'NAME_HOUSING_TYPE': housing_type,
            'FLAG_WORK_PHONE': work_phone,
            'FLAG_PHONE': phone,
            'FLAG_EMAIL': email,
            'OCCUPATION_TYPE': occupation,
            'CNT_FAM_MEMBERS': fam_members,
            'Age': age,
            'Is_Unemployed': is_unemployed,
            'Years_Employed': years_employed
        }
        
        # 3. Create DataFrame
        df_input = pd.DataFrame([input_data])
        
        # 4. Transform using Label Encoders
        label_encoders = preprocessor['label_encoders']
        for col in preprocessor['categorical_cols']:
            le = label_encoders[col]
            val = df_input.loc[0, col]
            # Handle unseen labels by falling back to 'Unknown' or first class
            if val not in le.classes_:
                if 'Unknown' in le.classes_:
                    df_input.loc[0, col] = 'Unknown'
                else:
                    df_input.loc[0, col] = le.classes_[0]
            df_input[col] = le.transform(df_input[col])
            
        # Reorder columns exactly
        df_input = df_input[preprocessor['features_order']]
        
        # 5. Run prediction
        pred = model.predict(df_input)[0]
        proba = model.predict_proba(df_input)[0]
        
        # is_high_risk = 1 is Rejected (High Risk)
        # is_high_risk = 0 is Approved (Low Risk)
        if pred == 1:
            status = "Rejected"
            confidence = proba[1] * 100
        else:
            status = "Approved"
            confidence = proba[0] * 100
            
        # 6. Prepare summary details for results UI
        details = {
            "Gender": "Male" if gender == "M" else "Female",
            "Owns Car": "Yes" if own_car == "Y" else "No",
            "Owns Property": "Yes" if own_realty == "Y" else "No",
            "Children": children,
            "Annual Income": f"${income:,.2f}",
            "Income Category": income_type,
            "Education": education,
            "Marital Status": family_status,
            "Housing": housing_type,
            "Employment Duration": "Unemployed" if is_unemployed else f"{years_employed:.1f} Years",
            "Occupation": occupation if occupation != "Unknown" else "Not Specified",
            "Family Size": int(fam_members),
            "Age": f"{int(age)} Years"
        }
        
        # 7. Add analyst recommendations
        recommendations = []
        if status == "Approved":
            recommendations.append("Applicant exhibits a stable income and low default probability.")
            if income > 150000:
                recommendations.append("High income level supports premium card eligibility.")
            if years_employed > 3:
                recommendations.append("Stable job history indicates low occupational risk.")
        else:
            recommendations.append("Applicant is flagged as high-risk based on historical credit trends.")
            if is_unemployed:
                recommendations.append("Current unemployment status contributes significantly to high risk.")
            if income < 50000:
                recommendations.append("Debt-to-income ratio may be elevated given total annual income.")
            if years_employed < 1 and not is_unemployed:
                recommendations.append("Short employment history may imply temporary financial instability.")
                
        return render_template(
            'result.html', 
            status=status, 
            confidence=f"{confidence:.1f}%", 
            details=details,
            recommendations=recommendations,
            raw_input=input_data
        )
        
    except Exception as e:
        import traceback
        error_msg = traceback.format_exc()
        print(error_msg)
        return f"Prediction Error: {str(e)}", 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

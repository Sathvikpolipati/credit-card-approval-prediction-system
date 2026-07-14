import os
import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

def preprocess_data(raw_app_path, raw_credit_path, output_csv_path, output_preprocessor_path):
    print("Starting data preprocessing pipeline...")
    
    # 1. Load data
    if not os.path.exists(raw_app_path) or not os.path.exists(raw_credit_path):
        raise FileNotFoundError("Raw data files not found. Ensure application_record.csv and credit_record.csv are in data/raw/")
        
    app_df = pd.read_csv(raw_app_path)
    credit_df = pd.read_csv(raw_credit_path)
    print(f"Loaded {len(app_df)} application records and {len(credit_df)} credit records.")
    
    # 2. Define target variable (is_high_risk)
    # We define high-risk (1) as STATUS in ['1', '2', '3', '4', '5'] (30+ days past due)
    # and low-risk (0) as STATUS in ['C', 'X', '0'] (0-29 days past due or no loan)
    credit_df['is_high_risk'] = credit_df['STATUS'].isin(['1', '2', '3', '4', '5']).astype(int)
    grouped_credit = credit_df.groupby('ID')['is_high_risk'].max().reset_index()
    print(f"Grouped credit history: {len(grouped_credit)} unique client IDs.")
    print(f"High risk client distribution:\n{grouped_credit['is_high_risk'].value_counts(normalize=True) * 100}")
    
    # 3. Merge datasets
    merged_df = pd.merge(app_df, grouped_credit, on='ID', how='inner')
    print(f"Merged dataset shape (inner join): {merged_df.shape}")
    
    # 4. Clean and drop duplicates
    # Remove duplicate records on client ID
    merged_df = merged_df.drop_duplicates(subset=['ID'], keep='first')
    print(f"Dataset shape after dropping duplicate IDs: {merged_df.shape}")
    
    # Fill missing values in OCCUPATION_TYPE
    merged_df['OCCUPATION_TYPE'] = merged_df['OCCUPATION_TYPE'].fillna('Unknown')
    
    # 5. Feature Engineering
    # DAYS_BIRTH -> Age in years (positive)
    merged_df['Age'] = -merged_df['DAYS_BIRTH'] / 365.25
    
    # DAYS_EMPLOYED -> Years_Employed (positive) and Is_Unemployed
    # Positive DAYS_EMPLOYED (365243) means unemployed.
    merged_df['Is_Unemployed'] = (merged_df['DAYS_EMPLOYED'] > 0).astype(int)
    merged_df['Years_Employed'] = np.where(merged_df['DAYS_EMPLOYED'] <= 0, -merged_df['DAYS_EMPLOYED'] / 365.25, 0.0)
    
    # Drop raw days features and uninformative/constant features like FLAG_MOBIL
    cols_to_drop = ['DAYS_BIRTH', 'DAYS_EMPLOYED', 'FLAG_MOBIL']
    merged_df = merged_df.drop(columns=cols_to_drop)
    
    # 6. Encode Categorical Variables
    categorical_cols = [
        'CODE_GENDER', 'FLAG_OWN_CAR', 'FLAG_OWN_REALTY', 
        'NAME_INCOME_TYPE', 'NAME_EDUCATION_TYPE', 
        'NAME_FAMILY_STATUS', 'NAME_HOUSING_TYPE', 'OCCUPATION_TYPE'
    ]
    
    label_encoders = {}
    encoded_df = merged_df.copy()
    
    for col in categorical_cols:
        le = LabelEncoder()
        # Add 'Unknown' fallback if it's not in the data to ensure robust runtime mapping
        unique_vals = list(encoded_df[col].unique())
        if 'Unknown' not in unique_vals and col == 'OCCUPATION_TYPE':
            unique_vals.append('Unknown')
            
        le.fit(unique_vals)
        encoded_df[col] = le.transform(encoded_df[col])
        label_encoders[col] = le
        print(f"Encoded {col}: classes found {le.classes_}")
        
    # Save encoders to pkl for deployment
    preprocessor = {
        'label_encoders': label_encoders,
        'categorical_cols': categorical_cols,
        'numerical_cols': ['AMT_INCOME_TOTAL', 'Age', 'Years_Employed', 'CNT_CHILDREN', 'CNT_FAM_MEMBERS'],
        'features_order': [
            'CODE_GENDER', 'FLAG_OWN_CAR', 'FLAG_OWN_REALTY', 'CNT_CHILDREN',
            'AMT_INCOME_TOTAL', 'NAME_INCOME_TYPE', 'NAME_EDUCATION_TYPE',
            'NAME_FAMILY_STATUS', 'NAME_HOUSING_TYPE', 'FLAG_WORK_PHONE',
            'FLAG_PHONE', 'FLAG_EMAIL', 'OCCUPATION_TYPE', 'CNT_FAM_MEMBERS',
            'Age', 'Is_Unemployed', 'Years_Employed'
        ]
    }
    
    os.makedirs(os.path.dirname(output_preprocessor_path), exist_ok=True)
    with open(output_preprocessor_path, 'wb') as f:
        pickle.dump(preprocessor, f)
    print(f"Saved preprocessor mapping to {output_preprocessor_path}")
    
    # Save processed CSV
    os.makedirs(os.path.dirname(output_csv_path), exist_ok=True)
    # Reorder columns to have ID, Features, then Target (is_high_risk)
    final_cols = ['ID'] + preprocessor['features_order'] + ['is_high_risk']
    encoded_df = encoded_df[final_cols]
    
    encoded_df.to_csv(output_csv_path, index=False)
    print(f"Saved processed dataset to {output_csv_path} (Shape: {encoded_df.shape})")
    
if __name__ == "__main__":
    raw_app = os.path.join("data", "raw", "application_record.csv")
    raw_credit = os.path.join("data", "raw", "credit_record.csv")
    processed_csv = os.path.join("data", "processed", "final_merged_data.csv")
    preprocessor_path = os.path.join("models", "preprocessor.pkl")
    
    preprocess_data(raw_app, raw_credit, processed_csv, preprocessor_path)

import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, f1_score

def train_logistic(data_path, model_path):
    print("Training Logistic Regression Model...")
    
    # 1. Load processed data
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Processed dataset not found at {data_path}. Run preprocessing first.")
        
    df = pd.read_csv(data_path)
    
    # Separate features and target
    X = df.drop(columns=['ID', 'is_high_risk'])
    y = df['is_high_risk']
    
    # 2. Train-test split (stratified)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Train size: {X_train.shape}, Test size: {X_test.shape}")
    
    # 3. Create pipeline (Scaling + Logistic Regression)
    # class_weight='balanced' automatically adjusts weights inversely proportional to class frequencies
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('classifier', LogisticRegression(class_weight='balanced', random_state=42, max_iter=1000))
    ])
    
    # 4. Fit the model
    pipeline.fit(X_train, y_train)
    
    # 5. Evaluate
    y_pred = pipeline.predict(X_test)
    y_pred_proba = pipeline.predict_proba(X_test)[:, 1]
    
    print("\n=== Logistic Regression Evaluation ===")
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    f1 = f1_score(y_test, y_pred)
    print(f"ROC-AUC Score: {roc_auc:.4f}")
    print(f"F1 Score: {f1:.4f}")
    
    # 6. Save model pipeline
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    with open(model_path, 'wb') as f:
        pickle.dump(pipeline, f)
    print(f"Saved Logistic Regression model to {model_path}")
    
if __name__ == "__main__":
    processed_csv = os.path.join("data", "processed", "final_merged_data.csv")
    model_file = os.path.join("models", "logistic_model.pkl")
    train_logistic(processed_csv, model_file)

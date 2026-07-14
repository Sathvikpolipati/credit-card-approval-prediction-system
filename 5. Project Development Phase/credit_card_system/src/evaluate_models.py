import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

# Import training functions
from train_logistic import train_logistic
from train_decision_tree import train_decision_tree
from train_random_forest import train_random_forest

def evaluate_all_models(data_path):
    print("==================================================")
    print("RUNNING PIPELINE: TRAINING AND EVALUATING MODELS")
    print("==================================================")
    
    # 1. Train models individually
    os.makedirs("models", exist_ok=True)
    
    train_logistic(data_path, os.path.join("models", "logistic_model.pkl"))
    print("-" * 50)
    train_decision_tree(data_path, os.path.join("models", "decision_tree_model.pkl"))
    print("-" * 50)
    train_random_forest(data_path, os.path.join("models", "random_forest_model.pkl"))
    print("-" * 50)
    
    # 2. Load the trained models and evaluate on a consistent test set
    df = pd.read_csv(data_path)
    X = df.drop(columns=['ID', 'is_high_risk'])
    y = df['is_high_risk']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    models_dict = {
        "Logistic Regression": "logistic_model.pkl",
        "Decision Tree": "decision_tree_model.pkl",
        "Random Forest": "random_forest_model.pkl"
    }
    
    results = []
    
    for model_name, file_name in models_dict.items():
        model_path = os.path.join("models", file_name)
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
            
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
        
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, zero_division=0)
        recall = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        
        results.append({
            "Model": model_name,
            "Accuracy": accuracy,
            "Precision": precision,
            "Recall": recall,
            "F1-Score": f1,
            "ROC-AUC": roc_auc
        })
        
    results_df = pd.DataFrame(results)
    
    print("\n==================================================")
    print("METRIC COMPARISON TABLE")
    print("==================================================")
    print("| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |")
    print("|---|---|---|---|---|---|")
    for r in results:
        print(f"| {r['Model']} | {r['Accuracy']:.4f} | {r['Precision']:.4f} | {r['Recall']:.4f} | {r['F1-Score']:.4f} | {r['ROC-AUC']:.4f} |")
    
    # Identify the best model based on ROC-AUC
    best_row = results_df.loc[results_df['ROC-AUC'].idxmax()]
    best_model_name = best_row['Model']
    best_model_roc = best_row['ROC-AUC']
    print(f"\nBest Model: {best_model_name} (ROC-AUC: {best_model_roc:.4f})")
    print("==================================================")
    
if __name__ == "__main__":
    import sys
    sys.path.append(os.path.abspath("src"))
    processed_csv = os.path.join("data", "processed", "final_merged_data.csv")
    evaluate_all_models(processed_csv)

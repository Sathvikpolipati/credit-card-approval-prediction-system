# Credit Card Approval Prediction System

A complete end-to-end Machine Learning pipeline and Flask web application that automates the credit card application screening process. The system uses a Random Forest classifier trained on historical applicant demographic details and loan history records to predict whether a credit card application will be approved (low risk) or rejected (high risk).

---

## Project Structure

```
Credit-Card-Approval-Prediction/
│
├── data/                               
│   ├── raw/                            # Original application and credit CSV files
│   │   ├── application_record.csv      
│   │   └── credit_record.csv           
│   └── processed/                      # Merged, cleaned, and encoded final dataset
│       └── final_merged_data.csv       
│
├── notebooks/                          
│   ├── 01_data_exploration.ipynb       # EDA, descriptive statistics, and univariate plots
│   └── 02_feature_engineering.ipynb    # Missing value imputation, age parsing, and encoding
│
├── src/                                # Core ML Pipeline logic
│   ├── __init__.py
│   ├── data_preprocessing.py           # Preprocessing script to clean and merge raw data
│   ├── train_logistic.py               # Trains and evaluates Logistic Regression
│   ├── train_random_forest.py          # Trains and evaluates Random Forest
│   ├── train_decision_tree.py          # Trains and evaluates Decision Tree
│   └── evaluate_models.py              # Compares models and saves evaluation metrics
│
├── models/                             
│   ├── preprocessor.pkl                # Label encoders and feature schemas
│   ├── logistic_model.pkl              
│   ├── random_forest_model.pkl         # The final chosen model to be loaded by Flask
│   └── decision_tree_model.pkl         
│
├── app/                                # Flask Web Application
│   ├── static/                         
│   │   ├── css/
│   │   │   └── style.css               # Modern styling with premium glassmorphism
│   │   └── js/
│   │       └── script.js               # Toggle actions, field boundaries, and load animations
│   ├── templates/                      
│   │   ├── home.html                   # Landing page
│   │   ├── index.html                  # Input form for applicant details
│   │   └── result.html                 # Approved / Rejected outcome screen
│   └── app.py                          # The Flask server script
│
├── .gitignore                          
├── requirements.txt                    # List of Python dependencies
└── README.md                           # Setup and execution instructions
```

---

## Setup & Installation

### 1. Prerequisites
- Python 3.8 or higher installed on your system.

### 2. Install Dependencies
Clone the repository, navigate to the project directory, and install the package requirements:
```bash
pip install -r requirements.txt
```

---

## ML Pipeline Execution

The pipeline is fully automated and modular. To run each stage:

### 1. Data Preprocessing
Clean the raw datasets, perform feature engineering (e.g. converting birth/employment days to years, handling missing values), label encode categorical columns, and merge datasets:
```bash
python src/data_preprocessing.py
```
This saves:
- `data/processed/final_merged_data.csv`
- `models/preprocessor.pkl`

### 2. Train and Evaluate Models
Execute model training for all 3 classifiers (Logistic Regression, Decision Tree, Random Forest), log evaluation metrics on a stratified validation set, print a metric comparison table, and save models under `models/`:
```bash
python src/evaluate_models.py
```

### Deployed Model Results (Comparison)
Below is the evaluation summary on the hold-out test set:

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC | Deployed Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Logistic Regression | 55.49% | 13.33% | 50.58% | 21.10% | 0.5457 | |
| Decision Tree | 66.28% | 16.69% | 46.74% | 24.59% | 0.6215 | |
| **Random Forest** | **83.87%** | **37.32%** | **54.55%** | **44.32%** | **0.7965** | **Loaded by Flask (`random_forest_model.pkl`)** |

*Note: Since the dataset is highly imbalanced, we leveraged class-weight balancing inside the training algorithms to achieve high recall on the delinquent (high-risk) class.*

---

## Running the Web Application

Launch the Flask web server to interact with the model:
```bash
python app/app.py
```

Navigate to `http://127.0.0.1:5000` in your web browser. 

### Supported Scenarios:
1. **Automated Credit Card Screening**: A credit analyst enters a candidate's profile to receive an instant risk assessment.
2. **High-Risk Candidate Screening**: Compliance filters check if an applicant has past delinquent loan history.
3. **Self-Service Check**: A prospective customer inputs details on the form to check card eligibility before starting a formal request.

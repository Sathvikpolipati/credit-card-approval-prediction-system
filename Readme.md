# 💳 Credit Card Approval Prediction System

## 📖 Overview

The **Credit Card Approval Prediction System** is a Machine Learning-based web application that predicts whether a credit card application is likely to be **Approved** or **Rejected** based on an applicant's demographic, financial, and employment details. The system compares multiple Machine Learning classification algorithms, automatically selects the best-performing model, and provides instant predictions through an interactive Flask web application.

This project demonstrates how Artificial Intelligence and Machine Learning can assist banks and financial institutions in automating the credit approval process, reducing manual effort, improving accuracy, and minimizing financial risk.

---

# 🚨 Problem Statement

Financial institutions receive thousands of credit card applications every day. Manually evaluating each application is time-consuming, expensive, and prone to human error.

This project leverages Machine Learning algorithms to analyze historical applicant information and predict whether a credit card application should be approved or rejected based on the applicant's financial profile and credit history.

---

# 🎯 Objectives

- Predict credit card approval using applicant data.
- Compare multiple Machine Learning classification algorithms.
- Automatically select the best-performing model.
- Provide a simple and interactive web interface.
- Assist financial institutions in making faster and more reliable credit decisions.

---

# ✨ Features

- 💳 Predicts Credit Card Approval using Machine Learning
- 🤖 Compares multiple ML Algorithms:
  - Logistic Regression
  - Decision Tree
  - Random Forest
- 📊 Automatically selects the best-performing model
- ⚖ Handles imbalanced datasets using class weighting
- 🌐 Flask-based responsive web application
- 📈 Displays model evaluation metrics
- 🚀 Fast and easy prediction interface
- ☁ Ready for cloud deployment (Render, Railway, IBM Cloud)

---

# 🛠 Technology Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Saving | Joblib |
| Web Framework | Flask |
| Frontend | HTML, CSS, Bootstrap |
| Version Control | Git & GitHub |

---

# 📂 Repository Structure

```
Credit-Card-Approval-Prediction/

├── data/
│   ├── raw/
│   ├── processed/
│
├── notebooks/
│
├── src/
│   ├── data_preprocessing.py
│   ├── train_logistic.py
│   ├── train_decision_tree.py
│   ├── train_random_forest.py
│   └── evaluate_models.py
│
├── models/
│   ├── preprocessor.pkl
│   ├── logistic_model.pkl
│   ├── decision_tree_model.pkl
│   └── random_forest_model.pkl
│
├── app/
│   ├── templates/
│   ├── static/
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

# 📊 Dataset

The Machine Learning model is trained using historical applicant and credit history data.

### Features Used

| Feature | Description |
|----------|-------------|
| Gender | Applicant Gender |
| Car Ownership | Whether applicant owns a car |
| Property Ownership | Whether applicant owns property |
| Number of Children | Total children |
| Annual Income | Applicant annual income |
| Income Type | Employment income type |
| Education | Education qualification |
| Marital Status | Applicant marital status |
| Housing Type | Type of residence |
| Age | Applicant age |
| Employment Years | Years of employment |
| Family Members | Family size |
| Credit History | Previous credit record |
| Approval Status | Target Variable (Approved / Rejected) |

---

# 🧠 Machine Learning Models

The following classification algorithms were evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

The model with the highest **F1-Score** is selected and saved for prediction.

---

# ⚙ Project Workflow

1. Dataset Collection
2. Data Cleaning & Preprocessing
3. Feature Engineering
4. Label Encoding
5. Train Multiple Models
6. Evaluate Model Performance
7. Save Best Model
8. Integrate with Flask
9. Predict Credit Card Approval

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/your-username/Credit-Card-Approval-Prediction.git
```

## Navigate to Project

```bash
cd Credit-Card-Approval-Prediction
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# 📈 Model Evaluation

The models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score

The best-performing model is deployed in the web application.

---

# 💻 Application Features

- 🏠 Home Page
- 📝 Credit Card Application Form
- ⚡ Instant Approval Prediction
- 📊 Model Performance Dashboard
- 📱 Responsive User Interface

---

# 🧪 Testing

The application has been tested using:

- Functional Testing
- Integration Testing
- User Interface Testing
- Performance Testing

---

# 🌍 Deployment

The Flask application can be deployed on:

- Render
- Railway
- IBM Cloud
- Heroku

---

# 📸 Screenshots

Add screenshots of:

- Home Page
- Application Form
- Prediction Result
- Model Performance Dashboard

---

# 🚀 Future Enhancements

- Real-time Credit Score API Integration
- Explainable AI (XAI) for prediction reasoning
- Fraud Detection Module
- Customer Dashboard
- Email Notification System
- Mobile Application
- Deep Learning Models

---

# 👥 Team Members

- Your Name
- Team Member 2
- Team Member 3

---

# 📚 Documentation

This repository contains complete project documentation, including:

- Requirement Analysis
- System Design
- Project Planning
- Machine Learning Development
- Testing
- Documentation
- Demonstration

---

# 📄 License

This project is developed for academic and educational purposes.

---

# 🙏 Acknowledgements

- UCI Machine Learning Repository
- Kaggle Datasets
- Scikit-learn
- Flask
- Python Community
- Open Source Community
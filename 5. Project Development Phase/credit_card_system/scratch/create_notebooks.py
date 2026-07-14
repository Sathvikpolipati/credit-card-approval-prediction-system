import json
import os

def create_notebook_01():
    # 01_data_exploration.ipynb
    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# 01. Data Exploration & Descriptive Analysis\n",
                    "\n",
                    "This notebook performs exploratory data analysis (EDA) on the Credit Card Approval Prediction raw dataset to understand its characteristics, column distributions, and check for missing values."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import pandas as pd\n",
                    "import numpy as np\n",
                    "import matplotlib.pyplot as plt\n",
                    "import seaborn as sns\n",
                    "import os\n",
                    "\n",
                    "# Set aesthetic style\n",
                    "sns.set_theme(style=\"whitegrid\")\n",
                    "plt.rcParams[\"figure.figsize\"] = (10, 6)"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 1. Load the Datasets"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "app_path = os.path.join(\"..\", \"data\", \"raw\", \"application_record.csv\")\n",
                    "credit_path = os.path.join(\"..\", \"data\", \"raw\", \"credit_record.csv\")\n",
                    "\n",
                    "app_df = pd.read_csv(app_path)\n",
                    "credit_df = pd.read_csv(credit_path)\n",
                    "\n",
                    "print(f\"Application Record Shape: {app_df.shape}\")\n",
                    "print(f\"Credit Record Shape: {credit_df.shape}\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 2. Basic Dataset Information"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "print(\"=== Application Info ===\")\n",
                    "app_df.info()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "print(\"=== Credit Record Info ===\")\n",
                    "credit_df.info()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 3. Check for Missing Values & Duplicates"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "print(\"Missing values in Application:\")\n",
                    "print(app_df.isnull().sum())\n",
                    "print(\"\\nMissing values in Credit:\")\n",
                    "print(credit_df.isnull().sum())"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 4. Univariate Analysis\n",
                    "Let's explore the distribution of income, gender, education level, and loan status."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Gender Distribution\n",
                    "sns.countplot(data=app_df, x='CODE_GENDER', palette='viridis')\n",
                    "plt.title('Gender Distribution of Applicants')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Income Distribution (Log-Scale due to skewness)\n",
                    "sns.histplot(data=app_df, x='AMT_INCOME_TOTAL', kde=True, bins=50, color='blue')\n",
                    "plt.title('Income Distribution of Applicants')\n",
                    "plt.xscale('log')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Education Type\n",
                    "sns.countplot(data=app_df, y='NAME_EDUCATION_TYPE', order=app_df['NAME_EDUCATION_TYPE'].value_counts().index, palette='crest')\n",
                    "plt.title('Education Level of Applicants')\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Status Distribution in Credit Record\n",
                    "sns.countplot(data=credit_df, x='STATUS', order=['X', 'C', '0', '1', '2', '3', '4', '5'], palette='magma')\n",
                    "plt.title('Loan Overdue Status Distribution')\n",
                    "plt.show()"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }
    
    with open(os.path.join("notebooks", "01_data_exploration.ipynb"), "w") as f:
        json.dump(notebook, f, indent=2)

def create_notebook_02():
    # 02_feature_engineering.ipynb
    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# 02. Feature Engineering & Target Definition\n",
                    "\n",
                    "This notebook implements missing value imputation, engineers variables (Age, Years Employed, Unemployed flag), aggregates the credit status into a binary target variable, merges the datasets, and encodes categorical columns."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import pandas as pd\n",
                    "import numpy as np\n",
                    "import os\n",
                    "from sklearn.preprocessing import LabelEncoder"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 1. Load the Datasets"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "app_df = pd.read_csv(os.path.join(\"..\", \"data\", \"raw\", \"application_record.csv\"))\n",
                    "credit_df = pd.read_csv(os.path.join(\"..\", \"data\", \"raw\", \"credit_record.csv\"))"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 2. Missing Value Imputation\n",
                    "OCCUPATION_TYPE contains missing values, which we will fill with 'Unknown'."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "app_df['OCCUPATION_TYPE'] = app_df['OCCUPATION_TYPE'].fillna('Unknown')\n",
                    "print(f\"Missing values in OCCUPATION_TYPE after imputation: {app_df['OCCUPATION_TYPE'].isnull().sum()}\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 3. Handle Negative Days Columns\n",
                    "- DAYS_BIRTH represents the age in days (negative values). We convert it to a positive float value in years.\n",
                    "- DAYS_EMPLOYED represents employment length. Positive values (365243) mean unemployed; negative values indicate years employed. We create an `Is_Unemployed` binary feature and transform `DAYS_EMPLOYED` to positive `Years_Employed`."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Convert DAYS_BIRTH\n",
                    "app_df['Age'] = -app_df['DAYS_BIRTH'] / 365.25\n",
                    "\n",
                    "# Convert DAYS_EMPLOYED\n",
                    "app_df['Is_Unemployed'] = (app_df['DAYS_EMPLOYED'] > 0).astype(int)\n",
                    "app_df['Years_Employed'] = np.where(app_df['DAYS_EMPLOYED'] <= 0, -app_df['DAYS_EMPLOYED'] / 365.25, 0.0)\n",
                    "\n",
                    "# Drop raw days and uninformative features\n",
                    "app_df = app_df.drop(columns=['DAYS_BIRTH', 'DAYS_EMPLOYED', 'FLAG_MOBIL'])\n",
                    "app_df.head()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 4. Define Target Variable\n",
                    "We define High Risk (1) as an applicant having any status of '1', '2', '3', '4', or '5' in their history. Other clients are low risk (0)."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "credit_df['is_high_risk'] = credit_df['STATUS'].isin(['1', '2', '3', '4', '5']).astype(int)\n",
                    "grouped_credit = credit_df.groupby('ID')['is_high_risk'].max().reset_index()\n",
                    "print(grouped_credit['is_high_risk'].value_counts())"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 5. Merge Datasets"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "merged_df = pd.merge(app_df, grouped_credit, on='ID', how='inner')\n",
                    "merged_df = merged_df.drop_duplicates(subset=['ID'], keep='first')\n",
                    "print(f\"Merged unique shape: {merged_df.shape}\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 6. Label Encoding Categorical Features"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "cat_cols = ['CODE_GENDER', 'FLAG_OWN_CAR', 'FLAG_OWN_REALTY', \n",
                    "            'NAME_INCOME_TYPE', 'NAME_EDUCATION_TYPE', \n",
                    "            'NAME_FAMILY_STATUS', 'NAME_HOUSING_TYPE', 'OCCUPATION_TYPE']\n",
                    "\n",
                    "for col in cat_cols:\n",
                    "    le = LabelEncoder()\n",
                    "    merged_df[col] = le.fit_transform(merged_df[col])\n",
                    "    \n",
                    "print(\"Preprocessed columns:\")\n",
                    "print(merged_df.dtypes)\n",
                    "\n",
                    "# Save final processed file\n",
                    "os.makedirs(os.path.join(\"..\", \"data\", \"processed\"), exist_ok=True)\n",
                    "merged_df.to_csv(os.path.join(\"..\", \"data\", \"processed\", \"final_merged_data.csv\"), index=False)\n",
                    "print(\"Final dataset saved successfully!\")"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }
    
    with open(os.path.join("notebooks", "02_feature_engineering.ipynb"), "w") as f:
        json.dump(notebook, f, indent=2)

if __name__ == "__main__":
    create_notebook_01()
    create_notebook_02()
    print("Notebooks created successfully!")

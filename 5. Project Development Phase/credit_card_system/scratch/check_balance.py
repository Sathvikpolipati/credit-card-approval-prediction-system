import pandas as pd
import numpy as np

app_df = pd.read_csv("application_record.csv")
credit_df = pd.read_csv("credit_record.csv")

app_ids = set(app_df["ID"])
credit_ids = set(credit_df["ID"])
overlap_ids = app_ids.intersection(credit_ids)

print(f"Unique IDs in application_record: {len(app_ids)}")
print(f"Unique IDs in credit_record: {len(credit_ids)}")
print(f"Overlap: {len(overlap_ids)}")

# Define target variable using status >= '2' (which is '2', '3', '4', '5')
# Let's see the statuses in credit_record
print("\nStatus distribution in credit_record:")
print(credit_df["STATUS"].value_counts())

# Aggregating by ID: mark as 1 if any status is '2', '3', '4', '5'
credit_df["is_high_risk"] = credit_df["STATUS"].isin(['2', '3', '4', '5']).astype(int)
grouped = credit_df.groupby("ID")["is_high_risk"].max().reset_index()

print("\nGrouped is_high_risk distribution:")
print(grouped["is_high_risk"].value_counts())
print("Percentage high risk:", grouped["is_high_risk"].mean() * 100)

# Merge grouped with application_record
merged = pd.merge(app_df, grouped, on="ID", how="inner")
print(f"\nMerged dataset size: {merged.shape}")
print("Merged is_high_risk distribution:")
print(merged["is_high_risk"].value_counts())
print("Merged percentage high risk:", merged["is_high_risk"].mean() * 100)

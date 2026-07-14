import pandas as pd
import os

files = ["application_record.csv", "credit_record.csv", "creditcard.csv"]
for f in files:
    if os.path.exists(f):
        print(f"\n=== Inspecting {f} ===")
        # Read first few rows
        try:
            df = pd.read_csv(f, nrows=5)
            print("Columns:", list(df.columns))
            print("First row:\n", df.iloc[0].to_dict())
            # Get length
            num_lines = sum(1 for line in open(f, 'r', encoding='utf-8', errors='ignore'))
            print("Approximate row count:", num_lines - 1)
        except Exception as e:
            print(f"Error reading {f}: {e}")
    else:
        print(f"\n{f} does not exist!")

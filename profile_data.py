import pandas as pd
import os

data_path = 'data' # Ensure your CSVs are in this folder
print(f"{'Table Name':<25} | {'Rows':<10} | {'Columns':<10}")
print("-" * 50)

for file in sorted(os.listdir(data_path)):
    if file.endswith('.csv'):
        df = pd.read_csv(os.path.join(data_path, file))
        print(f"{file:<25} | {len(df):<10} | {len(df.columns):<10}")
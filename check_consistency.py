import pandas as pd

df = pd.read_parquet('data/generated_data.parquet')

# Check consistency
# biomarker_x == 0 should mean vol and area are 0
print("Inconsistency check:")
inconsistent = df[(df['biomarker_x'] == 0) & ((df['biomarker_x_percent_vol'] != 0) | (df['biomarker_x_percent_area'] != 0))]
print(f"Number of rows where biomarker_x is 0 but vol/area is NOT 0: {len(inconsistent)}")

inconsistent2 = df[(df['biomarker_x'] == 1) & (df['biomarker_x_percent_vol'] == 0) & (df['biomarker_x_percent_area'] == 0)]
print(f"Number of rows where biomarker_x is 1 but vol and area ARE 0: {len(inconsistent2)}")

# Missing values overlap
print(f"\nTotal rows: {len(df)}")
print(f"Rows with any NaN: {df.isnull().any(axis=1).sum()}")
print(f"Rows after dropping all NaNs: {len(df.dropna())}")

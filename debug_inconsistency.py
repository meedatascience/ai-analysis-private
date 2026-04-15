import pandas as pd
df = pd.read_parquet('data/generated_data.parquet')
inconsistent = df[(df['biomarker_x'] == 0) & ((df['biomarker_x_percent_vol'] != 0) | (df['biomarker_x_percent_area'] != 0))]
print(inconsistent[['biomarker_x', 'biomarker_x_percent_vol', 'biomarker_x_percent_area']])

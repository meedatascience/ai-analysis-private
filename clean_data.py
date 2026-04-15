import pandas as pd
import numpy as np

def clean_data(input_path, output_path):
    df = pd.read_parquet(input_path)

    # 1. Consistency: If biomarker_x is 0, percent_vol and percent_area must be 0
    mask_x_0 = (df['biomarker_x'] == 0)
    df.loc[mask_x_0, 'biomarker_x_percent_vol'] = df.loc[mask_x_0, 'biomarker_x_percent_vol'].fillna(0)
    df.loc[mask_x_0, 'biomarker_x_percent_area'] = df.loc[mask_x_0, 'biomarker_x_percent_area'].fillna(0)

    # Also ensure they are actually 0 if they were some other value (though exploration didn't show this)
    df.loc[mask_x_0, 'biomarker_x_percent_vol'] = 0
    df.loc[mask_x_0, 'biomarker_x_percent_area'] = 0

    # 2. Consistency: If percent_vol > 0 or percent_area > 0, biomarker_x must be 1
    mask_x_nonzero = (df['biomarker_x_percent_vol'] > 0) | (df['biomarker_x_percent_area'] > 0)
    df.loc[mask_x_nonzero, 'biomarker_x'] = 1

    # 3. Consistency: If percent_vol == 0 and percent_area == 0 and biomarker_x is NaN,
    # we can reasonably infer biomarker_x is 0
    mask_x_zero_both = (df['biomarker_x_percent_vol'] == 0) & (df['biomarker_x_percent_area'] == 0) & (df['biomarker_x'].isnull())
    df.loc[mask_x_zero_both, 'biomarker_x'] = 0

    # 4. Complete Case Analysis for the rest
    initial_len = len(df)
    df_clean = df.dropna().copy()
    final_len = len(df_clean)

    # Ensure types are correct
    cat_cols = ['sex', 'race', 'ethnicity', 'smoking_status', 'vitamin_z', 'biomarker_x', 'hooliganism_event']
    for col in cat_cols:
        df_clean[col] = df_clean[col].astype('category')

    df_clean.to_parquet(output_path)

    print(f"Initial rows: {initial_len}")
    print(f"Rows after consistency fixes and dropping remaining NaNs: {final_len}")
    print(f"Dropped {initial_len - final_len} rows ({((initial_len - final_len)/initial_len)*100:.2f}%)")
    return df_clean

if __name__ == "__main__":
    clean_data('data/generated_data.parquet', 'data/cleaned_data.parquet')

import pandas as pd
import matplotlib.pyplot as plt
from lifelines import KaplanMeierFitter, CoxPHFitter
import numpy as np

def run_survival_analysis(input_path):
    df = pd.read_parquet(input_path)

    # Ensure types for lifelines
    # Categorical variables need to be dummy encoded for CoxPH
    df_cox = df.drop(columns=['patient_id'])

    # 1. Kaplan-Meier / Cumulative Incidence
    kmf = KaplanMeierFitter()

    plt.figure(figsize=(10, 6))

    groups = df['biomarker_x'].unique()
    for g in sorted(groups):
        mask = (df['biomarker_x'] == g)
        kmf.fit(df.loc[mask, 'study_time_years'],
                event_observed=df.loc[mask, 'hooliganism_event'],
                label=f'Biomarker X={g}')
        # Cumulative Incidence = 1 - Survival
        (1 - kmf.survival_function_).plot(ax=plt.gca())

    plt.title('Cumulative Incidence of Hooliganism by Biomarker X Presence')
    plt.xlabel('Years')
    plt.ylabel('Cumulative Incidence')
    plt.savefig('cumulative_incidence.png')

    # 2. Cox Proportional Hazards - Primary Analysis (biomarker_x)
    # Prepare data: convert categories to dummies
    df_cox_primary = pd.get_dummies(df_cox.drop(columns=['biomarker_x_percent_vol', 'biomarker_x_percent_area']), drop_first=True)

    # Ensure all columns are numeric
    for col in df_cox_primary.columns:
        if df_cox_primary[col].dtype.name == 'category' or df_cox_primary[col].dtype == object:
             df_cox_primary[col] = df_cox_primary[col].astype(float)
        elif df_cox_primary[col].dtype == bool:
             df_cox_primary[col] = df_cox_primary[col].astype(float)

    cph = CoxPHFitter()
    cph.fit(df_cox_primary, duration_col='study_time_years', event_col='hooliganism_event')

    with open('survival_results.txt', 'w') as f:
        f.write("--- Cox PH Primary Analysis (biomarker_x) ---\n")
        f.write(cph.summary.to_string())
        f.write("\n\n")

        # 3. Cox PH - Aspects of biomarker (vol and area)
        # We only look at these among those who have the biomarker?
        # Or include 0 for those who don't. The prompt asks if aspects are associated.

        # Vol analysis
        df_cox_vol = pd.get_dummies(df_cox.drop(columns=['biomarker_x', 'biomarker_x_percent_area']), drop_first=True)
        for col in df_cox_vol.columns:
            if df_cox_vol[col].dtype == bool: df_cox_vol[col] = df_cox_vol[col].astype(float)
        cph_vol = CoxPHFitter()
        cph_vol.fit(df_cox_vol, duration_col='study_time_years', event_col='hooliganism_event')
        f.write("--- Cox PH Volume Analysis ---\n")
        f.write(cph_vol.summary.to_string())
        f.write("\n\n")

        # Area analysis
        df_cox_area = pd.get_dummies(df_cox.drop(columns=['biomarker_x', 'biomarker_x_percent_vol']), drop_first=True)
        for col in df_cox_area.columns:
            if df_cox_area[col].dtype == bool: df_cox_area[col] = df_cox_area[col].astype(float)
        cph_area = CoxPHFitter()
        cph_area.fit(df_cox_area, duration_col='study_time_years', event_col='hooliganism_event')
        f.write("--- Cox PH Area Analysis ---\n")
        f.write(cph_area.summary.to_string())
        f.write("\n\n")

    print("Survival analysis complete. Results in survival_results.txt and cumulative_incidence.png")

if __name__ == "__main__":
    run_survival_analysis('data/cleaned_data.parquet')

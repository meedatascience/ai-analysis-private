import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_eda_plots(input_path):
    df = pd.read_parquet(input_path)

    sns.set_theme(style="whitegrid")

    # 1. Demographic distributions
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    sns.histplot(df['age'], kde=True, ax=axes[0, 0]).set_title('Age Distribution')
    sns.countplot(x='sex', data=df, ax=axes[0, 1]).set_title('Sex Distribution')
    sns.countplot(x='race', data=df, ax=axes[0, 2]).set_title('Race Distribution')
    sns.countplot(x='ethnicity', data=df, ax=axes[1, 0]).set_title('Ethnicity Distribution')
    sns.countplot(x='smoking_status', data=df, ax=axes[1, 1]).set_title('Smoking Status')
    sns.histplot(df['alcohol_drinks_per_week'], kde=True, ax=axes[1, 2]).set_title('Alcohol Consumption')
    plt.tight_layout()
    plt.savefig('eda_demographics.png')

    # 2. Biomarker and Outcome
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    sns.countplot(x='biomarker_x', hue='hooliganism_event', data=df)
    plt.title('Hooliganism by Biomarker X Presence')

    plt.subplot(1, 2, 2)
    # Filter only those with biomarker_x == 1 for continuous measures
    df_x1 = df[df['biomarker_x'] == 1.0]
    sns.boxplot(x='hooliganism_event', y='biomarker_x_percent_vol', data=df_x1)
    plt.title('Biomarker X % Vol by Hooliganism (if X present)')
    plt.tight_layout()
    plt.savefig('eda_biomarker_outcome.png')

    # 3. Correlation heatmap (numeric only)
    plt.figure(figsize=(10, 8))
    # Convert categorical to numeric for correlation where sensible
    df_corr = df.copy()
    for col in df_corr.select_dtypes(['category']).columns:
        df_corr[col] = df_corr[col].cat.codes
    sns.heatmap(df_corr.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig('eda_correlation.png')

    print("EDA plots generated: eda_demographics.png, eda_biomarker_outcome.png, eda_correlation.png")

if __name__ == "__main__":
    generate_eda_plots('data/cleaned_data.parquet')

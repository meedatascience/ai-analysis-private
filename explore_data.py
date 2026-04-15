import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_parquet('data/generated_data.parquet')

# EDA
print("--- Data Info ---")
print(df.info())
print("\n--- Descriptive Statistics ---")
print(df.describe(include='all'))

# Check for missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Check unique values for categorical columns
cat_cols = ['sex', 'race', 'ethnicity', 'smoking_status', 'vitamin_z', 'biomarker_x', 'hooliganism_event']
for col in cat_cols:
    print(f"\n--- {col} counts ---")
    print(df[col].value_counts())

# Basic visualizations
plt.figure(figsize=(15, 10))
plt.subplot(2, 3, 1)
sns.histplot(df['age'], kde=True)
plt.title('Age Distribution')

plt.subplot(2, 3, 2)
sns.countplot(x='sex', data=df)
plt.title('Sex Distribution')

plt.subplot(2, 3, 3)
sns.histplot(df['study_time_years'], kde=True)
plt.title('Study Time Distribution')

plt.subplot(2, 3, 4)
sns.countplot(x='hooliganism_event', data=df)
plt.title('Hooliganism Event')

plt.subplot(2, 3, 5)
sns.countplot(x='biomarker_x', data=df)
plt.title('Biomarker X')

plt.tight_layout()
plt.savefig('eda_basics.png')
print("\nEDA basic plot saved as eda_basics.png")

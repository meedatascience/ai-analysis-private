import os

def validate():
    required_files = [
        'data/cleaned_data.parquet',
        'eda_demographics.png',
        'eda_biomarker_outcome.png',
        'eda_correlation.png',
        'table_1.csv',
        'cumulative_incidence.png',
        'survival_results.txt',
        'analysis_report.md'
    ]

    missing = []
    for f in required_files:
        if not os.path.exists(f):
            missing.append(f)

    if missing:
        print(f"Validation FAILED: Missing files: {missing}")
        return False

    with open('analysis_report.md', 'r') as f:
        content = f.read()

    required_sections = [
        'Exploratory Data Analysis',
        'Descriptive Statistics',
        'Table 1',
        'Survival Analysis',
        'Cox Proportional Hazards',
        'Research Questions and Answers',
        'biomarker_x associated with the development of hooliganism',
        'aspects of biomarker_x',
        'patient characteristics associated'
    ]

    missing_sections = []
    for s in required_sections:
        if s not in content:
            missing_sections.append(s)

    if missing_sections:
        print(f"Validation FAILED: Missing sections/content in report: {missing_sections}")
        return False

    print("Validation PASSED: All files and report sections are present.")
    return True

if __name__ == "__main__":
    if validate():
        exit(0)
    else:
        exit(1)

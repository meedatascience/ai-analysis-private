# Data Dictionary: `simulated_data.parquet`

This file contains simulated demographic and clinical data for patients followed for up to 5 years. 

| Variable | Description |
| :--- | :--- |
| **patient_id** | Unique numeric identifier for each patient. |
| **age** | Patient's age in years at baseline (Continuous). |
| **sex** | Patient's biological sex (`Male` or `Female`). |
| **race** | Patient's self-reported race (`White`, `Black`, `Asian`, or `Other`). |
| **ethnicity** | Patient's self-reported ethnicity (`Hispanic` or `Non-Hispanic`). |
| **smoking_status** | Patient's smoking history (`Never`, `Former`, or `Current`). |
| **alcohol_drinks_per_week** | The self-reported typical number of alcoholic drinks consumed per week. |
| **vitamin_z** | Binary indicator for whether the patient uses Vitamin Z (`1` = Yes, `0` = No). |
| **biomarker_x** | Binary indicator for the presence of Biomarker X (`1` = Present, `0` = Absent). |
| **biomarker_x_percent_vol** | The continuous percentage volume of Biomarker X (0 for patients where Biomarker X is absent). |
| **biomarker_x_percent_area** | The continuous percentage surface area of Biomarker X in Region Y (0 for patients where Biomarker X is absent). |
| **study_time_years** | Total observation time in years for the patient, representing time to either the event or right-censoring. |
| **hooliganism_event** | Binary indicator for whether the target outcome clinical event (hooliganism) occurred during the observation time (`1` = Event occurred, `0` = Censored). |

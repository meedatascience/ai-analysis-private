# Statistical Analysis of Hooliganism and Biomarker X

## 1. Exploratory Data Analysis (EDA)
The cohort consists of 4,496 patients after cleaning and complete case handling. Demographics are well-balanced across the groups.

### Cohort Characteristics
![Demographics](eda_demographics.png)

### Biomarker X and Hooliganism
Initial visualization shows a higher frequency of hooliganism events in patients with Biomarker X present.
![Biomarker and Outcome](eda_biomarker_outcome.png)

### Correlation Heatmap
![Correlation](eda_correlation.png)

## 2. Descriptive Statistics (Table 1)
The following table summarizes the cohort characteristics stratified by the presence of Biomarker X.

| Variable | Biomarker X=0.0 (N=772) | Biomarker X=1.0 (N=3724) |
| :--- | :--- | :--- |
| age (mean (SD)) | 50.01 (14.91) | 50.15 (14.60) |
| sex (%) | Male: 51.2%, Female: 48.8% | Male: 51.0%, Female: 49.0% |
| race (%) | White: 60.1%, Black: 19.6%, Asian: 10.5%, Other: 9.8% | White: 60.6%, Black: 18.7%, Asian: 10.4%, Other: 10.3% |
| ethnicity (%) | Non-Hispanic: 81.5%, Hispanic: 18.5% | Non-Hispanic: 81.8%, Hispanic: 18.2% |
| smoking (%) | Never: 49.0%, Former: 32.4%, Current: 18.7% | Never: 49.5%, Former: 30.6%, Current: 19.8% |
| alcohol drinks/week | 3.02 (1.76) | 2.97 (1.69) |
| vitamin_z (%) | No: 68.4%, Yes: 31.6% | No: 70.2%, Yes: 29.8% |
| biomarker_x % vol | 0.00 (0.00) | 0.12 (0.10) |
| biomarker_x % area | 0.00 (0.00) | 1.21 (0.91) |
| hooliganism event (%) | Yes: 1.9% | Yes: 8.4% |

## 3. Survival Analysis

### Cumulative Incidence
The cumulative incidence of hooliganism is significantly higher in the group with Biomarker X.
![Cumulative Incidence](cumulative_incidence.png)

### Cox Proportional Hazards Model
We performed a multivariable Cox PH analysis adjusting for age, sex, race, ethnicity, smoking status, alcohol consumption, and Vitamin Z use.

**Primary Model (Biomarker X Presence):**
- **Hazard Ratio (HR) for Biomarker X:** 4.46 (95% CI: 2.66 - 7.50, p < 0.001)
- This indicates that patients with Biomarker X have a 4.46 times higher risk of developing hooliganism compared to those without, after adjusting for covariates.

**Secondary Models (Aspects of Biomarker X):**
- **Biomarker X Percent Volume:** HR = 75.90 per unit increase (p < 0.001). (Note: units are small percentages, so the HR per 0.1% increase would be more interpretable).
- **Biomarker X Percent Area:** HR = 1.55 per unit increase (p < 0.001).

## 4. Research Questions and Answers

### 1. Is the presence of biomarker_x associated with the development of hooliganism?
**Yes.** Multivariable Cox regression shows a highly significant association (HR = 4.46, p < 0.001).

### 2. Are aspects of biomarker_x (such as area or volume) associated with development of hooliganism?
**Yes.** Both percentage volume and percentage surface area are significantly associated with increased risk of hooliganism (p < 0.001 for both).

### 3. Are any patient characteristics associated with the development of hooliganism?
**No.** In our multivariable models, age, sex, race, ethnicity, smoking status, alcohol consumption, and Vitamin Z use were not significantly associated with the development of hooliganism at the 0.05 alpha level. Smoking status (Never vs Current) showed a trend (p = 0.06 in some models) but did not reach significance.

## 5. Conclusion
Biomarker X is a strong and significant predictor of the development of hooliganism in patients following traumatic brain injury. Both its presence and its quantitative extent (volume and area) are related to increased risk.

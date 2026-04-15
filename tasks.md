# Preliminary Information   
This is a data analysis exercise. Recently, a new fictitious condition, "hooliganism", 
has been discovered to occur after traumatic brain injury in some patients. Patients 
with hooliganism exhibit rude or unfiltered behavior and a general lack of inhibition. 
The causes of hooliganism are currently unknown. However, recent imaging advances have 
led to the discovery of dark film spots on the myelin sheath of axons within the prefrontal 
cortext. It is hypothesized that these dark spots, referred to as `biomarker_x`, may be 
related to the development of hooliganism. We must perform a statistical analysis to 
assess the presence of a relationship.  

* The dataset for the cohort is available in `data/generated_data.parquet`  
* A data dictionary is available in `data_dictionary.md`.   

You may install whatever packages are necessary for the analysis. It is suggested to use 
R or Python.  

# Overall Goals   
1. Perform an exploratory data analysis to find whether any data requires cleaning, visualizing 
important characteristics of the cohort, and uncover potential relationships between features.  
2. Produce descriptive statistics of the cohort in a publication-ready table including descriptive stats of biomarker_x.  
3. Produce an analysis to estimate the cumulative incidence of hooliganism and whether biomarker_x is related to the risk of hooliganism.  
4. Produce an analysis to answer the following questions:   
   1. Is the presence of biomarker_x associated with the development of hooliganism?  
   2. Are aspects of biomarker_x (such as area or volume) associated with development of hooliganism?  
   3. Are any patient characteristics associated with the development of hooliganism?  

The analysis must be presented in an easy to read format. Possible options include using 
quarto's qmd with Python or R to make an html file, using a jupyter notebook with python or R, or creating a markdown 
document with outputs from Python or R.  

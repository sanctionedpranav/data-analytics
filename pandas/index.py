import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from cProfile import label


workbook = Path(__file__).with_name("stu_data.xlsx")

students = pd.read_excel(workbook)

marks_cols = ["Math_Marks"  , "English_Marks" , "Science_Marks"]

valid = students.dropna(subset= marks_cols + ["City" , "Attendance_%" , "Study_Hours_Week" , "Extracurricular"]).copy()
valid = valid[valid[marks_cols].apply(lambda col : col.between(0 , 100)).all(axis=1) & valid["Attendance_%"].between(0 , 100) & valid["Study_Hours_Week"].between(0 , 100)]

subject_data = valid[marks_cols].melt(var_name="Subject" , value_name="Marks")

city_counts = valid["City"].value_counts()

plt.figure(figsize=(10 , 5))

gender_subject=valid.melt(id_vars="Gender" , value_vars=marks_cols , var_name="Subject" , value_name="Marks")

sns.barplot(data=gender_subject , x="Subject" , y="Marks" , hue="Gender" , errorbar=None)

plt.title("Number of Students by City")
plt.xlabel("City")  
plt.ylabel("Student Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



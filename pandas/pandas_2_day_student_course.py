# %% [markdown]
# Pandas in 2 Days: Student Marks Explorer
#
# Small, working steps for beginners. Run every cell in order.
# The dataset is stu_data.xlsx and has 1,500 student records.

# %%
from pathlib import Path
import pandas as pd

print("Pandas version:", pd.__version__)

# %% [markdown]
# ## Load the Excel file
# Path finds the file. read_excel reads an Excel spreadsheet into a DataFrame,
# which is a table with rows and columns.

# %%
data_file = Path.cwd() / "stu_data.xlsx"
if not data_file.exists():
    data_file = Path.cwd() / "pandas" / "stu_data.xlsx"

students = pd.read_excel(data_file)
print("Rows and columns:", students.shape)

# %% [markdown]
# # Day 1: Look at and filter data
# ## First look
# head shows the first rows. shape gives row and column counts. columns lists
# column names. info shows types and missing values. describe summarizes numbers.

# %%
print(students.head())
print("\nShape:", students.shape)
print("\nColumns:", students.columns.tolist())
students.info()
print(students.describe())

# %% [markdown]
# ## Choose columns
# One pair of brackets selects one column. Two pairs select several columns.

# %%
names = students["Name"]
print(names.head())

basic_details = students[["Student_ID", "Name", "City"]]
print(basic_details.head())

# %% [markdown]
# ## Count and average
# mean calculates an average. max gives the largest value. value_counts counts
# every different value. nunique counts how many different values exist.

# %%
print("Average Math:", students["Math_Marks"].mean())
print("Highest English:", students["English_Marks"].max())
print("Different cities:", students["City"].nunique())
print(students["City"].value_counts())

# %% [markdown]
# ## Filter one condition
# == means equals. This creates True or False for every row.
# loc keeps rows where the condition is True.

# %%
is_delhi = students["City"] == "Delhi"
delhi_students = students.loc[is_delhi]
print(delhi_students.head())

# %% [markdown]
# ## Select rows and columns together
# loc has this pattern: table.loc[rows, columns].

# %%
delhi_names_marks = students.loc[
    students["City"] == "Delhi",
    ["Name", "Math_Marks", "Attendance_%"],
]
print(delhi_names_marks.head())

# %% [markdown]
# ## Comparison functions
# These short functions are the same as common comparison signs:
#
# ge(80) means greater than or equal to 80, like >= 80.
# gt(80) means greater than 80, like > 80.
# le(80) means less than or equal to 80, like <= 80.
# lt(80) means less than 80, like < 80.
# eq("Delhi") means equal to Delhi, like == "Delhi".
#
# They return True or False for every row.

# %%
math_80_or_more = students["Math_Marks"].ge(80)
print(math_80_or_more.head(10))
print("Students with Math 80 or more:", math_80_or_more.sum())

# %% [markdown]
# ## Filter two conditions
# & means AND. Put each condition in parentheses.
# This question is split into three small, testable steps.

# %%
good_math = students["Math_Marks"].ge(80)
good_science = students["Science_Marks"].ge(80)
both_good = good_math & good_science

print("Students with 80+ in Math and Science:", both_good.sum())

# %%
two_subject_stars = students.loc[
    both_good,
    ["Name", "Math_Marks", "Science_Marks"],
]
print(two_subject_stars.head(10))

# %% [markdown]
# ## More useful filters
# between(85, 100) checks a range including 85 and 100.
# isin(list) checks whether each value occurs in a list.

# %%
good_attendance = students["Attendance_%"].between(85, 100)
print("Attendance 85 to 100:", good_attendance.sum())

selected_cities = students["City"].isin(["Delhi", "Mumbai", "Chennai"])
print("Students in three selected cities:", selected_cities.sum())

# %% [markdown]
# ### Practice 1
# Show students whose attendance is below 75%.

# %%
low_attendance = students["Attendance_%"].lt(75)
answer_1 = students.loc[low_attendance, ["Name", "City", "Attendance_%"]]
print(answer_1.head(10))

# %% [markdown]
# ## Sort data
# sort_values puts a column in order. ascending=False means largest first.
# head(5) then keeps the first five rows.

# %%
math_high_to_low = students.sort_values("Math_Marks", ascending=False)
print(math_high_to_low.head(5)[["Name", "Math_Marks"]])

# %% [markdown]
# nlargest(5, "Attendance_%") is a shortcut:
# it returns the five rows with the largest values in Attendance_%.
# It does not change the original students table.

# %%
best_attendance = students.nlargest(5, "Attendance_%")
print(best_attendance[["Name", "City", "Attendance_%"]])

# %% [markdown]
# ## Missing values and duplicates
# isna finds blank values. sum counts the True values.
# duplicated finds repeated rows. copy makes an independent safe copy.

# %%
print(students.isna().sum())
print("Repeated complete rows:", students.duplicated().sum())
print("Repeated student IDs:", students["Student_ID"].duplicated().sum())

# %%
students_clean = students.copy()

# fillna replaces blanks. median is the middle numeric value.
science_middle_mark = students_clean["Science_Marks"].median()
students_clean["Science_Marks"] = students_clean["Science_Marks"].fillna(science_middle_mark)

# A text label is clearer than leaving an activity blank.
students_clean["Extracurricular"] = students_clean["Extracurricular"].fillna("Not recorded")
print(students_clean.isna().sum())

# %% [markdown]
# ## Create columns
# sum(axis=1) adds across a row. mean(axis=1) averages across a row.
# The result is saved in a new column.

# %%
mark_cols = ["Math_Marks", "Science_Marks", "English_Marks"]

students_clean["Total_Marks"] = students_clean[mark_cols].sum(axis=1)
students_clean["Average_Marks"] = students_clean[mark_cols].mean(axis=1)
print(students_clean[["Name", "Total_Marks", "Average_Marks"]].head())

# %% [markdown]
# ## Simple Pass or Needs support column
# all(axis=1) asks: are all three subject conditions True in this row?
# where chooses the first text when true, otherwise the second text.

# %%
passed_every_subject = students_clean[mark_cols].ge(40).all(axis=1)
students_clean["Result"] = passed_every_subject.map({
    True: "Pass",
    False: "Needs support",
})
print(students_clean["Result"].value_counts())

# %% [markdown]
# # Day 2: Answer questions with summaries
# ## Group by city
# groupby("City") makes one group for each city.
# mean then calculates one average for each group.
# reset_index changes the city names back into a normal column.

# %%
city_math_average = students_clean.groupby("City")["Math_Marks"].mean()
print(city_math_average)

# %%
city_math_table = city_math_average.reset_index()
city_math_table.columns = ["City", "Average_Math"]
print(city_math_table.sort_values("Average_Math", ascending=False))

# %% [markdown]
# ## Count each group
# size counts rows in each group.

# %%
students_per_city = students_clean.groupby("City").size()
print(students_per_city)

# %% [markdown]
# ## Multiple summaries
# agg means aggregate, or calculate several summaries at once.
# size counts students, mean calculates averages, and round(2) keeps two decimals.

# %%
city_summary = students_clean.groupby("City").agg(
    Students=("Student_ID", "size"),
    Average_Marks=("Average_Marks", "mean"),
    Average_Attendance=("Attendance_%", "mean"),
)
city_summary = city_summary.round(2)
print(city_summary)

# %% [markdown]
# ### Practice 2
# Find the average English mark for each gender.

# %%
english_by_gender = students_clean.groupby("Gender")["English_Marks"].mean()
print(english_by_gender.round(2))

# %% [markdown]
# ## Pivot table
# A pivot table is a compact summary. This one shows average marks by city.

# %%
city_subjects = pd.pivot_table(
    students_clean,
    index="City",
    values=mark_cols,
    aggfunc="mean",
)
print(city_subjects.round(2))

# %% [markdown]
# ## Crosstab
# crosstab counts combinations. This shows how many students of each gender are
# in every city.

# %%
city_gender_count = pd.crosstab(students_clean["City"], students_clean["Gender"])
print(city_gender_count)

# %% [markdown]
# ## Change wide data to long data with melt
# The marks start in three columns. melt makes two columns: Subject and Marks.
# This shape is useful for charts and subject comparisons.

# %%
long_marks = students_clean.melt(
    id_vars=["Student_ID", "Name", "City"],
    value_vars=mark_cols,
    var_name="Subject",
    value_name="Marks",
)
print(long_marks.head())

# %%
# str.replace changes the displayed subject label only.
long_marks["Subject"] = long_marks["Subject"].str.replace("_Marks", "", regex=False)
subject_average = long_marks.groupby("Subject")["Marks"].mean()
print(subject_average.round(2))

# %% [markdown]
# ## Merge a small lookup table
# merge joins two tables using a shared column. how="left" keeps every student.

# %%
city_regions = pd.DataFrame({
    "City": ["Bengaluru", "Chennai", "Delhi", "Hyderabad", "Kolkata", "Mumbai", "Pune"],
    "Region": ["South", "South", "North", "South", "East", "West", "West"],
})
students_with_region = students_clean.merge(city_regions, on="City", how="left")
print(students_with_region[["Name", "City", "Region"]].head())

# %% [markdown]
# ## Make a small report table

# %%
kpis = pd.DataFrame({
    "Metric": ["Students", "Average marks", "Average attendance", "Students with 80+ average"],
    "Value": [
        len(students_clean),
        students_clean["Average_Marks"].mean(),
        students_clean["Attendance_%"].mean(),
        students_clean["Average_Marks"].ge(80).sum(),
    ],
})
kpis["Value"] = kpis["Value"].round(2)
print(kpis)

# %% [markdown]
# ## Save your result
# to_csv writes a comma-separated file. to_excel writes an Excel file.
# Remove the comment sign from one command after checking your report.

# %%
# city_summary.to_csv(data_file.parent / "city_summary.csv")
# city_summary.to_excel(data_file.parent / "city_summary.xlsx")

# %% [markdown]
# ## Optional chart
# First install once in a notebook: %pip install matplotlib seaborn
# Then remove comment signs below.

# %%
# import seaborn as sns
# sns.barplot(x=subject_average.index, y=subject_average.values)
# This bar chart compares average marks by subject.

# %% [markdown]
# ## Final practice
# 1. Use ge(75) to count students with an average mark of 75 or more.
# 2. Use sort_values to find the five lowest attendance values.
# 3. Use groupby to find the average study hours for each city.
#
# Functions you learned:
# head, shape, columns, info, describe, mean, max, value_counts, nunique,
# loc, ge, gt, le, lt, eq, between, isin, sort_values, nlargest, isna,
# duplicated, copy, fillna, sum, all, map, groupby, agg, pivot_table,
# crosstab, melt, merge, to_csv, and to_excel.


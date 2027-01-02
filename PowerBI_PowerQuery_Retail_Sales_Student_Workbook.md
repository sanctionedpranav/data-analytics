# Power BI Practical Workbook
## Module 3: Power Query – Data Cleaning and Transformation

**Dataset:** `retail_sales_practice(1).csv`  
**Software:** Microsoft Power BI Desktop  
**Level:** Beginner to Intermediate

## Learning objectives

By completing this workbook, you will learn to import data, navigate Power Query, inspect data quality, change types, handle duplicates and nulls, replace values, split and merge columns, create custom and conditional columns, group/sort/filter data, pivot/unpivot, merge/append queries, combine monthly files and understand basic M language.

---

# 1. Understand the dataset

The retail transaction dataset contains 144 records and 16 columns covering 2025.

| Column | Meaning | Recommended type |
|---|---|---|
| `OrderID` | Transaction identifier | Text |
| `OrderDate` | Transaction date | Date |
| `MonthStart` | First day of transaction month | Date |
| `Region` | Sales region | Text |
| `State` | State | Text |
| `City` | City | Text |
| `Category` | Product category | Text |
| `Product` | Product name | Text |
| `Segment` | Customer segment | Text |
| `Channel` | Sales channel | Text |
| `Quantity` | Units sold | Whole Number |
| `UnitPrice` | Selling price per unit | Decimal Number |
| `SalesAmount` | Total sales value | Decimal Number |
| `UnitCost` | Cost per unit | Decimal Number |
| `CostAmount` | Total cost | Decimal Number |
| `ProfitAmount` | Profit value | Decimal Number |

Example transaction:

| Field | Example |
|---|---|
| OrderID | `ORD-0001` |
| OrderDate | `2025-01-21` |
| Region | `North` |
| Category | `Technology` |
| Product | `Monitor` |
| Quantity | `4` |
| UnitPrice | `12500` |
| SalesAmount | `50000` |
| UnitCost | `8500` |
| CostAmount | `34000` |
| ProfitAmount | `16000` |

Business calculations:

```text
SalesAmount = Quantity × UnitPrice = 4 × 12500 = 50000
CostAmount = Quantity × UnitCost = 4 × 8500 = 34000
ProfitAmount = SalesAmount - CostAmount = 50000 - 34000 = 16000
```

The source already contains calculated sales, cost and profit columns. We will validate them rather than overwrite them.

Business questions:
1. Which region generates the highest sales?
2. Which category generates the highest profit?
3. How do sales change month by month?
4. Which city generates the highest sales?
5. Which segment contributes the most revenue?
6. Which channel performs best?
7. Do stored sales and profit values match the underlying calculations?

---

# 2. Open Power BI Desktop

1. Open **Power BI Desktop**.
2. Choose a blank report if prompted.
3. Locate the **Home** tab and **Get data** command.

## Main views

| View | Purpose |
|---|---|
| Report | Build and interact with charts and reports |
| Table | Inspect data loaded into the model |
| Model | View tables and relationships |

The exact position of panes can vary by version and settings.

## Important screen areas

- **Ribbon:** Import, transform, model and view commands.
- **Report canvas:** Space for charts, cards, tables and slicers.
- **Data pane:** Lists tables and fields in the model.
- **Visualizations/formatting controls:** Choose and format visuals.
- **Page tabs:** Switch between report pages.

---

# 3. Import the CSV file

1. Select **Home → Get data → Text/CSV**.
2. Browse to `retail_sales_practice(1).csv`.
3. Select the file and choose Open.
4. Review the preview: headers, delimiter, dates and numeric values.
5. Select **Transform Data**.

**Transform Data** opens Power Query Editor so you can prepare the data before loading it. **Load** loads the data without first opening the transformation workspace.

---

# 4. Understand Power Query Editor

| Area | Purpose |
|---|---|
| Queries pane | Lists queries on the left |
| Data preview | Shows rows and columns |
| Ribbon | Contains transformation commands |
| Formula bar | Shows the M expression for the selected step |
| Query Settings | Shows query properties and Applied Steps |

Rename the imported query:

1. Right-click the query in the Queries pane.
2. Select Rename.
3. Enter `Retail_Sales`.

Main tabs:

- **Home:** Sources, row/column operations, Merge, Append and Close & Apply.
- **Transform:** Data types, Replace Values, Split, Merge, Pivot and Unpivot.
- **Add Column:** Custom Column, Conditional Column and Index Column.
- **View:** Formula Bar and data profiling tools.

---

# 5. Applied Steps

Every transformation is recorded as a step under **Query Settings → Applied Steps**.

Example:

```text
Source
Promoted Headers
Changed Type
Filtered Rows
Added Custom
```

Practical activity:

1. Select `Retail_Sales`.
2. Find Applied Steps on the right.
3. Select different steps and observe the preview.
4. Right-click a step to rename or delete it.

Applied Steps make transformations repeatable when the source is refreshed. Use meaningful names such as `Set_Data_Types` and `Validate_Sales`.

---

# 6. Data profiling

Data profiling helps you inspect data quality before changing values.

1. In Power Query Editor, select **View**.
2. Enable **Column Quality**.
3. Enable **Column Distribution**.
4. Enable **Column Profile**.
5. Change the profiling scope to the entire dataset if the option is available.

**Column Quality:** Shows valid, error and empty values.  
**Column Distribution:** Shows distinct/unique values and their distribution.  
**Column Profile:** Shows detailed statistics for the selected column.

Inspect `OrderID`, `Region`, `Category`, `Product`, `Channel`, `SalesAmount` and `ProfitAmount`.

Record your observations:

| Question | Observation |
|---|---|
| How many distinct regions are present? | |
| How many categories are present? | |
| Which channel values are present? | |
| Are there errors in SalesAmount? | |
| Are important fields empty? | |
| Is OrderID unique? | |

---

# 7. Change data types

Use the recommended types in Section 1.

Steps:

1. Select a column.
2. Click its data type icon beside the column name.
3. Choose the required type.

Alternatively, use **Transform → Data Type**.

Important examples:

- `OrderID` should be Text because it is an identifier, not a number to sum or average.
- `OrderDate` and `MonthStart` should be Date.
- `Quantity` should be Whole Number.
- Price, cost and amount columns should be Decimal Number.

If a conversion fails, inspect the values. For date or number formats that depend on regional conventions, use **Change Type → Using Locale**.

---

# 8. Remove duplicates

A duplicate must be defined according to the business meaning of the data.

For this exercise, `OrderID` is a candidate transaction identifier.

1. Select `OrderID`.
2. Inspect its distinct and unique counts.
3. If the business rule says each OrderID should occur once and duplicates exist, choose **Home → Remove Rows → Remove Duplicates**.

Important: these may be valid separate line items:

| OrderID | Product | Quantity |
|---|---|---:|
| 5001 | Laptop | 1 |
| 5001 | Mouse | 2 |

Do not remove rows based only on OrderID if an order can contain multiple products.

**Practice:** Check whether the 144 OrderIDs are distinct before removing anything. Record row counts before and after any justified removal.

---

# 9. Handle null and missing values

Null means missing or unknown. It is not automatically zero.

```text
SalesAmount = 0      recorded amount is zero
SalesAmount = null   amount is missing
```

To find nulls:

1. Select a column.
2. Open its filter dropdown.
3. Inspect whether `(null)` appears.
4. Check Column Quality as well.

Possible actions:
- Keep null when the value is unknown.
- Remove a row only when it is invalid for the analysis and removal is justified.
- Replace null only when a valid business rule supports it.
- Flag missing values for review.

Do not automatically replace missing sales with zero.

## Create a missing-value status column

Choose **Add Column → Custom Column**.

Name: `SalesStatus`

```powerquery
if [SalesAmount] = null
then "Missing"
else "Available"
```

## Fill Down

Use Fill Down when blank cells in a source report mean “same value as above”.

Example:

| Region | Sales |
|---|---:|
| North | 10000 |
| null | 15000 |
| null | 20000 |
| South | 12000 |

Select `Region` → **Transform → Fill → Down**.

Result: the two nulls become North. Do not use Fill Down unless the source layout supports that interpretation.

---

# 10. Replace values

To practise without changing the base query:

1. Right-click `Retail_Sales`.
2. Select **Duplicate**.
3. Rename the copy `Region_Replace_Practice`.
4. Select `Region`.
5. Choose **Transform → Format → lowercase**.
6. Select the column and choose **Transform → Replace Values**.
7. Find `north`, replace with `North`, and select OK.

A Custom Column can also standardize text:

```powerquery
Text.Proper(Text.Trim([Region]))
```

This trims leading/trailing spaces and converts text to proper case.

Values such as `North`, `north` and `NORTH` can otherwise appear as separate categories.

---

# 11. Split columns

Splitting separates one column into multiple columns.

Example: `ORD-0001`

1. Duplicate the base query for practice.
2. Select `OrderID`.
3. Choose **Transform → Split Column → By Delimiter**.
4. Select or enter `-`.
5. Split at the left-most delimiter.
6. Select OK.
7. Rename the columns `OrderPrefix` and `OrderNumber`.

Expected result:

| OrderPrefix | OrderNumber |
|---|---|
| ORD | 0001 |
| ORD | 0002 |

Keep `OrderNumber` as Text if leading zeros matter.

Another example: split `TECH-LAP-001` by `-` to get `TECH`, `LAP` and `001`.

Use cases include product codes, reference numbers, full names and email addresses.

---

# 12. Merge columns

Merging combines two or more columns into one.

Create a location label using City and State:

1. Duplicate the base query.
2. Select `City`.
3. Hold Ctrl and select `State`.
4. Choose **Transform → Merge Columns**.
5. Choose comma and space as the separator.
6. Name the result `Location`.
7. Select OK.

Example: `Bengaluru, Karnataka`.

Merge Columns may replace the selected columns. Use a duplicate query if you need to retain the originals.

---

# 13. Add custom columns

Custom Columns use M expressions.

## Recalculate sales

Choose **Add Column → Custom Column**.

Name: `Sales_Recalculated`

```powerquery
[Quantity] * [UnitPrice]
```

Set the result to Decimal Number.

## Validate sales

Name: `Sales_Check`

```powerquery
if Number.Round([Quantity] * [UnitPrice], 2)
    = Number.Round([SalesAmount], 2)
then "OK"
else "Review"
```

## Recalculate cost

Name: `Cost_Recalculated`

```powerquery
[Quantity] * [UnitCost]
```

## Validate cost

Name: `Cost_Check`

```powerquery
if Number.Round([Quantity] * [UnitCost], 2)
    = Number.Round([CostAmount], 2)
then "OK"
else "Review"
```

## Recalculate profit

Name: `Profit_Recalculated`

```powerquery
[SalesAmount] - [CostAmount]
```

## Validate profit

Name: `Profit_Check`

```powerquery
if Number.Round([SalesAmount] - [CostAmount], 2)
    = Number.Round([ProfitAmount], 2)
then "OK"
else "Review"
```

## Create a location field with M

```powerquery
[City] & ", " & [State]
```

Inspect the counts of OK and Review. Investigate mismatches rather than assuming the source is correct.

---

# 14. Conditional columns

A Conditional Column creates categories using business rules.

## Sales classification

Practice rules:

- SalesAmount >= 100000: High
- SalesAmount >= 25000: Medium
- Otherwise: Low

1. Choose **Add Column → Conditional Column**.
2. Name it `Sales_Category`.
3. Add the first condition: SalesAmount greater than or equal to 100000 → High.
4. Add the second: SalesAmount greater than or equal to 25000 → Medium.
5. Set Else to Low.
6. Select OK.

Equivalent M:

```powerquery
if [SalesAmount] >= 100000 then "High"
else if [SalesAmount] >= 25000 then "Medium"
else "Low"
```

These are practice thresholds, not official business targets.

## Profit status

Name: `Profit_Status`

```powerquery
if [ProfitAmount] > 0 then "Profitable"
else if [ProfitAmount] = 0 then "Break Even"
else "Loss"
```

## Quantity classification

Name: `Order_Size`

```powerquery
if [Quantity] >= 4 then "Bulk Order"
else if [Quantity] >= 2 then "Standard Order"
else "Single Unit"
```

Custom Column lets you write an expression; Conditional Column lets you define rules through a condition builder.

---

# 15. Group By

Group By summarizes rows.

## Total sales by region

1. Select `Region`.
2. Choose **Home → Group By**.
3. Choose Advanced if multiple aggregations are needed.
4. Group by `Region`.
5. New column name: `TotalSales`.
6. Operation: Sum.
7. Column: `SalesAmount`.
8. Select OK.

## Multiple regional metrics

Use Advanced Group By:

| New column | Operation | Column |
|---|---|---|
| TotalSales | Sum | SalesAmount |
| TotalProfit | Sum | ProfitAmount |
| TotalCost | Sum | CostAmount |
| TransactionCount | Count Rows | Not applicable |

More practice:

| Group by | Aggregation |
|---|---|
| Category | Sum of SalesAmount |
| MonthStart | Sum of SalesAmount |
| Channel | Count Rows |
| Segment | Sum of ProfitAmount |
| Region and Category | Sum of SalesAmount |

Group By converts transaction-level records into useful summaries.

---

# 16. Sort and filter

## Sort

Select a column dropdown and choose Sort Ascending or Sort Descending.

Practice:
- Sort SalesAmount descending.
- Sort OrderDate ascending.
- Sort Product alphabetically.

## Filter

1. Select a column's filter dropdown.
2. Select values or set a condition.
3. Select OK.

Practice:
- Region = North.
- Category = Technology.
- SalesAmount greater than 50000.
- OrderDate within a chosen period.

## Power Query filter vs report filter

| Power Query filter | Report filter or slicer |
|---|---|
| Applied during data preparation | Applied while exploring a report |
| Excluded rows are not loaded in the query result | Model data remains available |
| Recorded in Applied Steps | Used for interactive analysis |

Use a report slicer when report users need to switch between regions. Do not permanently filter out regions in Power Query for that purpose.

---

# 17. Pivot columns

Pivot converts values in a column into separate columns.

Goal: regional sales by category.

1. Right-click `Retail_Sales`.
2. Select **Reference**.
3. Rename it `Region_Category_Summary`.
4. Group by `Region` and `Category`.
5. Add `TotalSales` using Sum of `SalesAmount`.
6. Select `Category`.
7. Choose **Transform → Pivot Column**.
8. Select `TotalSales` as the Values Column.
9. If prompted, select Sum as the aggregation.
10. Select OK.

The output should contain a Region column and separate category columns.

---

# 18. Unpivot columns

Unpivot turns multiple columns into attribute-value rows.

Using the regional category summary:

1. Select `Region`.
2. Choose **Transform → Unpivot Columns → Unpivot Other Columns**.

Expected structure:

| Region | Attribute | Value |
|---|---|---:|
| North | Technology | Value |
| North | Furniture | Value |
| South | Technology | Value |

Rename `Attribute` to `Category` and `Value` to `SalesAmount`.

Another example:

Before:

| Region | January | February | March |
|---|---:|---:|---:|
| North | 10000 | 12000 | 15000 |
| South | 8000 | 9000 | 11000 |

After unpivoting month columns:

| Region | Month | Sales |
|---|---|---:|
| North | January | 10000 |
| North | February | 12000 |
| North | March | 15000 |
| South | January | 8000 |
| South | February | 9000 |
| South | March | 11000 |

Pivot turns values into columns; Unpivot turns columns into attribute-value rows.

---

# 19. Merge Queries

Merge Queries joins tables using matching columns. It is similar to a SQL JOIN.

## Create Product_Lookup

1. Right-click `Retail_Sales`.
2. Select Reference.
3. Rename it `Product_Lookup`.
4. Keep `Product`, `Category` and `UnitCost`.
5. Check that each Product has one consistent lookup record.
6. Remove duplicate combinations only when appropriate. Investigate conflicting mappings.

## Create Sales_Core

1. Right-click `Retail_Sales`.
2. Select Reference.
3. Rename it `Sales_Core`.
4. Keep `OrderID`, `Product`, `Quantity` and `SalesAmount`.

## Merge

1. Select `Sales_Core`.
2. Choose **Home → Merge Queries**.
3. Select `Product_Lookup` as the second table.
4. Select `Product` in both previews.
5. Choose **Left Outer**.
6. Select OK.
7. Expand the new nested-table column.
8. Select `Category` and `UnitCost`.
9. Select OK.

Join types:

| Join | Meaning |
|---|---|
| Left Outer | All rows from first table and matching rows from second |
| Right Outer | All rows from second table and matching rows from first |
| Full Outer | All rows from both tables |
| Inner | Only matching rows |
| Left Anti | Rows in first table without a match in second |
| Right Anti | Rows in second table without a match in first |

Merge Queries combines data during transformation. Model relationships connect tables in the Power BI model and are a separate concept.

---

# 20. Append Queries

Append stacks tables vertically. It is similar to SQL UNION ALL.

Create three Reference queries from `Retail_Sales`:

- `Sales_Jan_Apr`: January through April 2025.
- `Sales_May_Aug`: May through August 2025.
- `Sales_Sep_Dec`: September through December 2025.

Use `MonthStart` filters. Ensure the periods do not overlap or leave gaps.

Append:

1. Choose **Home → Append Queries**.
2. Select **Three or more tables**.
3. Add all three queries.
4. Select OK.
5. Rename the result `Sales_Consolidated`.

Validate that it contains 144 records and compare SalesAmount, CostAmount and ProfitAmount totals with the original dataset.

| Append | Merge |
|---|---|
| Adds rows vertically | Joins columns using matching keys |
| Combines similar tables | Adds related information |
| Similar to SQL UNION ALL | Similar to SQL JOIN |

---

# 21. Combine monthly files using Folder

Create sample monthly CSV files from the original annual dataset.

## Create files

Create a folder named `MonthlySales`:

```text
MonthlySales/
    Sales_2025_01.csv
    Sales_2025_02.csv
    Sales_2025_03.csv
```

Using Excel:

1. Open the original CSV.
2. Turn on filters with **Data → Filter**.
3. Filter `MonthStart` to January 2025.
4. Copy the header and visible January records to a new workbook.
5. Save as `Sales_2025_01.csv`.
6. Repeat for February and March.

All files must have compatible headers and data types. Copy only visible filtered records.

## Connect to the folder

1. Return to Power BI Desktop.
2. Choose **Home → Get Data → Folder**.
3. Browse to `MonthlySales`.
4. Select OK.
5. Review the file list.
6. Select **Combine & Transform Data**.

## Review the sample file

1. Check the delimiter and headers.
2. Confirm the correct columns are present.
3. Continue with the combination process.

Power Query creates helper queries and a function to apply the sample-file transformation to the other files.

## Validate the combined result

Check OrderID, OrderDate, Region, Category, Product, Quantity, SalesAmount and ProfitAmount.

Place a compatible April file in the same folder and refresh. It can be included if it passes the folder query's filters and has a compatible structure.

Keep unrelated files and duplicate exports out of the connected folder.

---

# 22. Introduction to M language

M is the formula language used by Power Query. Transformations made through the interface are represented as M expressions.

Open it using **Home → Advanced Editor**.

Simplified example:

```powerquery
let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\retail_sales_practice.csv"),
        [
            Delimiter = ",",
            Encoding = 65001,
            QuoteStyle = QuoteStyle.Csv
        ]
    ),

    PromotedHeaders =
        Table.PromoteHeaders(
            Source,
            [PromoteAllScalars = true]
        )

in
    PromotedHeaders
```

The file path is an example. Change it to the actual location of your CSV.

- `let` begins the query expression.
- `Source` is a step name.
- `PromotedHeaders` is another step.
- `in` identifies the final result returned by the query.

Useful M functions:

| Function | Purpose |
|---|---|
| `Table.SelectRows` | Filters rows |
| `Table.SelectColumns` | Keeps selected columns |
| `Table.RemoveColumns` | Removes columns |
| `Table.RenameColumns` | Renames columns |
| `Table.Distinct` | Removes duplicate rows |
| `Table.Sort` | Sorts rows |
| `Table.Group` | Groups rows |
| `Table.AddColumn` | Adds a column |
| `Table.TransformColumnTypes` | Changes data types |
| `Table.ReplaceValue` | Replaces values |
| `Table.Combine` | Combines tables vertically |
| `Table.NestedJoin` | Joins tables |
| `Text.Trim` | Removes leading/trailing spaces |
| `Text.Upper` | Converts text to uppercase |
| `Text.Lower` | Converts text to lowercase |
| `Text.Proper` | Converts text to proper case |
| `Number.Round` | Rounds a number |

Example: add a calculated column:

```powerquery
Table.AddColumn(
    Source,
    "RecalculatedProfit",
    each [SalesAmount] - [CostAmount],
    type number
)
```

Example: filter North region:

```powerquery
Table.SelectRows(
    Source,
    each [Region] = "North"
)
```

Example: remove columns:

```powerquery
Table.RemoveColumns(
    Source,
    {"UnitCost", "CostAmount"}
)
```

## M vs DAX

| M | DAX |
|---|---|
| Used in Power Query | Used in the Power BI model |
| Cleans and transforms data | Creates analytical calculations |
| Runs as part of query processing and refresh | Measures evaluate in report filter context |
| Uses `let` and `in` expressions | Uses DAX expressions and functions |

First perform transformations using the interface, then inspect the generated M code.

---

# 23. Complete practical project

## Project: Retail Sales Data Preparation Pipeline

Business scenario: A retail company needs a clean and validated dataset for reporting.

Complete these tasks in order:

1. Import the CSV and rename the query `Retail_Sales`.
2. Enable Column Quality, Column Distribution and Column Profile.
3. Profile the entire dataset.
4. Set correct data types for all 16 columns.
5. Check OrderID uniqueness and inspect nulls/errors.
6. Split OrderID using the hyphen delimiter.
7. Create a City and State location label in a practice query.
8. Create `Sales_Recalculated`, `Sales_Check`, `Cost_Recalculated`, `Cost_Check`, `Profit_Recalculated` and `Profit_Check`.
9. Create `Sales_Category`, `Profit_Status` and `Order_Size`.
10. Group sales and profit by Region.
11. Group sales by Category, MonthStart and Channel.
12. Group by Region and Category.
13. Pivot Category in the regional category summary.
14. Unpivot the category columns.
15. Create Product_Lookup and Sales_Core, then merge them on Product.
16. Create three period queries and append them.
17. Create January, February and March CSV files and combine them through the Folder connector.
18. Inspect M code in Advanced Editor.
19. Select **Home → Close & Apply**.
20. Save as `Retail_Sales_PowerBI_Practice.pbix`.

---

# 24. Build a basic report

After loading the prepared data, switch to Report View.

## Visual 1: Sales by Region

1. Select Clustered Bar Chart.
2. Add `Region` to the category axis.
3. Add `SalesAmount` to Values or the X-axis field well.
4. Confirm aggregation is Sum.
5. Sort by SalesAmount descending.

Question: Which region generates the highest sales?

## Visual 2: Monthly Sales Trend

1. Select Line Chart.
2. Add `MonthStart` to the X-axis.
3. Add `SalesAmount` to the Y-axis.
4. Ensure months are sorted chronologically.

Question: How do sales change throughout the year?

## Visual 3: Profit by Category

1. Select Clustered Column Chart.
2. Add `Category` to the X-axis.
3. Add `ProfitAmount` to the Y-axis.
4. Confirm Sum aggregation.

Question: Which category generates the highest total profit?

## Visual 4: Sales by Channel

1. Select Donut Chart.
2. Add `Channel` to Legend.
3. Add `SalesAmount` to Values.

Question: Which channel contributes the most sales?

## Visual 5: Slicers

Add slicers for Region, Category and Channel. Select different values and observe how the visuals respond.

---

# 25. Independent practice exercises

## Exercise A: Geography

1. Find distinct regions, states and cities.
2. Create a Location column.
3. Group total sales by City.
4. Sort cities by sales descending.

## Exercise B: Product

1. Find distinct products.
2. Group products by Category.
3. Calculate total profit by Product.
4. Create Product_Lookup.
5. Merge it with Sales_Core.

## Exercise C: Customer segment

1. Find distinct Segment values.
2. Group total sales by Segment.
3. Calculate average SalesAmount by Segment.
4. Create a conditional classification.

## Exercise D: Sales channel

1. Group by Channel.
2. Calculate total sales and transaction count.
3. Pivot Channel into columns.
4. Unpivot the result.

## Exercise E: Monthly analysis

1. Confirm OrderDate and MonthStart are Date types.
2. Group by MonthStart.
3. Calculate total SalesAmount and ProfitAmount.
4. Sort chronologically.
5. Build a line chart after loading.

---

# 26. Troubleshooting

| Problem | Possible reason | What to check |
|---|---|---|
| Date conversion error | Locale or format mismatch | Use Change Type → Using Locale |
| Number conversion error | Text in numeric field | Inspect and clean invalid values |
| Duplicate records remain | Incorrect duplicate key | Confirm the business key |
| Merge returns null | No matching key | Check spelling, spaces and types |
| Append creates extra columns | Different column names | Standardize headers |
| Folder combination fails | Inconsistent file structures | Check formats and headers |
| New file not included | Folder path or filter | Review folder query |
| Custom Column returns Error | Invalid expression or incompatible value | Inspect formula and source values |
| Merge increases row count | Multiple lookup matches | Check lookup-key uniqueness |

---

# 27. Best-practice checklist

- [ ] Keep an unchanged source query.
- [ ] Inspect data before transforming it.
- [ ] Enable data profiling.
- [ ] Set data types deliberately.
- [ ] Define the business key before removing duplicates.
- [ ] Do not replace null with zero without a business rule.
- [ ] Use meaningful query and step names.
- [ ] Use Reference queries for experiments and summaries.
- [ ] Validate calculated amounts.
- [ ] Check row counts before and after major transformations.
- [ ] Standardize join keys before merging.
- [ ] Check lookup-key uniqueness before expanding a merge.
- [ ] Standardize column names before appending.
- [ ] Keep folder inputs consistent.
- [ ] Validate totals before creating visuals.

---

# 28. Knowledge check

1. What is Power Query?
2. What is the purpose of Applied Steps?
3. What is the difference between Report View and Table View?
4. What does Column Quality show?
5. What is the difference between null and zero?
6. Why should OrderID be stored as Text?
7. Why is a repeated OrderID not always a duplicate transaction line?
8. What is the difference between Split Columns and Merge Columns?
9. What is the difference between Custom Column and Conditional Column?
10. What does Group By do?
11. What is the difference between Pivot and Unpivot?
12. What is the difference between Merge and Append?
13. What does a Left Outer join return?
14. Why should lookup keys be checked for uniqueness?
15. What does the Folder connector do?
16. What is M language?
17. What is the difference between M and DAX?
18. Why should SalesAmount be checked against Quantity multiplied by UnitPrice?

---

# 29. Final workflow

```text
IMPORT DATA
    |
    v
INSPECT DATA
    |
    v
PROFILE DATA
    |
    v
SET DATA TYPES
    |
    v
CLEAN DATA
    |
    v
TRANSFORM DATA
    |
    v
MERGE / APPEND
    |
    v
VALIDATE RESULTS
    |
    v
CLOSE & APPLY
    |
    v
BUILD REPORTS
```

A good Power BI report does not begin with a chart. It begins with data that has been properly inspected, cleaned, transformed and validated.

---

## Official learning resources

- Power BI Desktop: https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started
- Power Query overview: https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query
- Data profiling: https://learn.microsoft.com/en-us/power-query/data-profiling-tools
- Combine files overview: https://learn.microsoft.com/en-us/power-query/combine-files-overview
- Folder connector: https://learn.microsoft.com/en-us/power-query/connectors/folder
- M language: https://learn.microsoft.com/en-us/powerquery-m/

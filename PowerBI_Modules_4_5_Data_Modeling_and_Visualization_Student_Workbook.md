# Power BI Student Workbook
## Module 4: Data Modeling and Relationships | Module 5: Data Visualization

**Level:** Intermediate  
**Software:** Microsoft Power BI Desktop  
**Main practice file:** `retail_sales_practice.csv`  
**Final output:** `Retail_Sales_Performance_Dashboard.pbix`

---

# How to use this workbook

This workbook is designed to be followed while Power BI Desktop is open. Every practical section includes the business question, where to click, which fields to use, what to check, and an additional task to try independently.

Power BI's interface can vary slightly between releases and between the classic Visualizations pane and the newer on-object experience. When a pane or field-well name is different, look for the equivalent **Build visual**, **Data**, **Format visual**, or **Model** control. The workflow remains the same.

**Platform note:** Power BI Desktop is a Windows application. Learners using macOS generally need access to a Windows computer or an approved Windows virtual machine for the full Desktop workflow. The Power BI Service can be used in a browser for some authoring tasks, but its features and modelling workflow are not identical to Desktop.

## Before starting

1. Open the Power BI report saved after the previous Power Query module.
2. Confirm that the cleaned retail dataset is loaded.
3. In the Data pane, rename the main table to **Orders** if it has another name. To rename it, right-click the table name and select **Rename**.
4. Save a new copy using **File → Save As** and name it `Retail_Sales_Performance_Dashboard.pbix`.
5. Keep the original CSV unchanged. Do not overwrite the source file while practising.

## What is in the supplied retail dataset?

The practice file contains 144 fictional order records across 2025. The available fields are:

| Field | Meaning | Role in the model |
|---|---|---|
| `OrderID` | Order/transaction identifier | Fact-table identifier; generally count distinctly, not sum |
| `OrderDate` | Date the order was placed | Joins to Calendar |
| `MonthStart` | First day of the order's month | Useful for checking month-level summaries |
| `Region` | Sales region | Location attribute |
| `State` | State associated with the order | Location attribute |
| `City` | City associated with the order | Location attribute |
| `Category` | Product category | Product attribute |
| `Product` | Product name | Product lookup key, if unique |
| `Segment` | Consumer, Corporate, or Small Business segment | Customer-segment attribute |
| `Channel` | Online, Retail Store, or Partner | Sales-channel attribute |
| `Quantity` | Units sold | Numeric fact |
| `UnitPrice` | Selling price per unit | Numeric fact/price attribute |
| `SalesAmount` | Revenue for the row | Numeric fact |
| `UnitCost` | Cost per unit | Numeric fact/price attribute |
| `CostAmount` | Total cost for the row | Numeric fact |
| `ProfitAmount` | Profit for the row | Numeric fact |

**Important data limitation:** The supplied CSV does not contain `CustomerID`, customer names, email addresses, or individual customer profiles. It contains a `Segment` field. Therefore, the accurate model from the supplied data can analyse customer segments, but it cannot truthfully identify individual customers. A later exercise creates clearly labelled fictional customer IDs only to demonstrate the mechanics of a Customers-to-Orders relationship. Never describe those generated IDs as real customer information.

**Product note:** The CSV contains product names and categories but no `ProductID`. We can use `Product` as a natural key after checking that each product belongs to only one category. In a production database, a stable `ProductID` or `ProductKey` is often preferable.

---

# Module 4 — Data Modeling and Relationships

## Module outcomes

By the end of this module, you should be able to:

1. Explain how a Power BI data model is organised.
2. Identify fact tables, dimension tables, primary keys, and foreign keys.
3. Create and inspect one-to-one, one-to-many, and many-to-many relationships.
4. Set cardinality and cross-filter direction correctly.
5. Explain active and inactive relationships.
6. Build a star schema and recognise a snowflake schema.
7. Create a Calendar table and use it for date analysis.
8. Explain role-playing dimensions and filter propagation.
9. Troubleshoot incorrect totals caused by relationship design.

## 1. What is data modeling?

Data modeling is the process of organising tables and defining how they are connected so that Power BI can answer business questions consistently.

Imagine that a retailer stores information in separate places:

- Customers: who placed the orders.
- Products: what was sold.
- Orders: what was purchased and when.
- Calendar: dates, months, quarters, and years.

A report should be able to answer questions such as:

- What were total sales for the Consumer segment?
- Which products generated the highest profit?
- What were sales in each quarter?
- Which city contributed the most revenue?
- How did product performance change when a user selected one region?

The model tells Power BI how a selected value in one table should affect records in another table.

### A simple mental model

- **Tables** store related information.
- **Keys** identify records and connect tables.
- **Relationships** define the connections.
- **Dimensions** describe and filter business events.
- **Facts** store measurable business events.
- **Measures** calculate the numbers displayed in visuals.

### Practical example A — Flat table versus related tables

A flat table might repeat customer city, customer segment, product category, and product name on every order row. Repetition makes a file larger and can create inconsistent values if the same information is typed differently.

A model separates reusable descriptions into dimension tables and keeps transactions in a fact table. For example, the product name and category can live in `DimProduct`, while the order quantity and sales amount remain in `Orders`.

### Practical example B — A business filter

Suppose a report viewer selects `Technology` in a Product Category slicer. Power BI should use the model relationship to filter the related order rows, then recalculate Total Sales. You should not need to manually filter every chart separately.

### Try it

Before creating relationships, switch to **Model view** using the Model icon on the left navigation rail. Observe whether Power BI has already created any relationships. A newly imported single-table CSV may show only one table and no relationship lines. That is normal.

---

## 2. Why do we need relationships?

A relationship allows Power BI to combine information logically across tables without physically repeating all the descriptive columns in every table.

### Example A — Product analysis

`DimProduct` contains Product and Category. `Orders` contains Product, Quantity, SalesAmount, and ProfitAmount.

A relationship between `DimProduct[Product]` and `Orders[Product]` allows a visual to show sales by category even though Category is stored only in the product table.

### Example B — Calendar analysis

`Calendar` contains Date, Month, Quarter, and Year. `Orders` contains OrderDate and the sales amounts.

A relationship between `Calendar[Date]` and `Orders[OrderDate]` allows one date slicer to filter all related sales visuals.

### Example C — Customer segment analysis

A segment table contains each segment once. Orders contain the segment associated with each record. Connecting the two tables lets a segment slicer filter the order facts.

### What happens when a relationship is missing?

Power BI might not know how a field from one table should filter another table. You may see repeated totals, an unexpected many-to-many relationship, or a visual that does not respond to a slicer as expected.

### Try it

After building `DimProduct` and relating it to `Orders`, create a table visual with:

- `DimProduct[Category]`
- `[Total Sales]`

If each category shows its own sales value, the relationship is working. If every category shows the same grand total, inspect the relationship and the fields used in the visual.

---

## 3. Primary keys and foreign keys

A **primary key** uniquely identifies a row in a table. A **foreign key** is a column in another table that refers to that key.

Example:

| DimProduct — Product (primary key) | Category |
|---|---|
| Laptop | Technology |
| Monitor | Technology |
| Office Chair | Furniture |
| Notebook Pack | Office Supplies |

| Orders — OrderID | Product (foreign key) | Quantity |
|---|---|---:|
| ORD-0001 | Monitor | 4 |
| ORD-0002 | Laptop | 1 |
| ORD-0003 | Office Chair | 2 |

Here, `DimProduct[Product]` is the unique lookup key and `Orders[Product]` stores the matching value. In a database with numeric surrogate keys, the relationship might instead use `ProductKey`.

### Key rules

- The primary key must be unique in its table.
- A primary key should not contain blanks.
- The foreign key can repeat because many orders can refer to the same product.
- The related columns should have compatible data types.
- Values in the foreign key should match values in the primary key. Unmatched values can create blank or unknown members in reports.

### Practical example A — Check product uniqueness

1. Go to **Data view**.
2. Select `Orders`.
3. Select the `Product` column.
4. Use **Column tools** or the column menu to inspect distinct values, where available.
5. To validate properly, create the product dimension in the next section and make sure every product appears once.

### Practical example B — Check OrderID uniqueness

Create a temporary table visual containing `Orders[OrderID]`. If the CSV represents one row per order as supplied, each OrderID should occur once. In datasets with order lines, OrderID can repeat because one order can contain multiple products. In that case, OrderID is not a unique row key for the fact table; an order-line key or composite key may be needed.

### Common mistake

Do not use `SalesAmount`, `Product`, or `City` as a primary key in a table if the values repeat. A key identifies a row; it is not simply a column that looks important.

---

## 4. One-to-One relationships (1:1)

A one-to-one relationship means each row on the first side matches at most one row on the second side, and vice versa.

### Example A — Employee and employee profile

| Employee | EmployeeProfile |
|---|---|
| One employee ID per person | One profile row per employee ID |

Each employee has one profile, and each profile belongs to one employee.

### Example B — Customer and customer preferences

A company might store personal customer details in one table and optional preference details in another. If each customer has exactly one corresponding preference record, a one-to-one relationship may be appropriate.

### When is 1:1 useful?

It can separate sensitive, optional, or specialised attributes from a main entity table. However, if the tables are always used together and there is no design reason to separate them, combining them into one table may be simpler.

### Hands-on demonstration

This is a modelling demonstration; the retail CSV does not contain employee or profile tables.

1. In **Home → Enter data**, create a table named `Employee` with columns `EmployeeID` and `EmployeeName`.
2. Enter three unique IDs: `E001`, `E002`, `E003`.
3. Create another table named `EmployeeProfile` with `EmployeeID` and `WorkLocation`.
4. Enter the same three IDs once each.
5. Select **Load**.
6. Open **Model view**.
7. Drag `Employee[EmployeeID]` onto `EmployeeProfile[EmployeeID]`.
8. Double-click the relationship line or use **Manage relationships** to inspect its properties.
9. Set Cardinality to **One to one** if Power BI detects and permits it. Keep the relationship active.
10. Confirm that the diagram shows `1` at both ends.

### Check your understanding

Add a duplicate `E001` to `EmployeeProfile`. What happens to the one-to-one assumption? A column with duplicates cannot remain the unique one-side key. Undo the duplicate after observing the issue.

---

## 5. One-to-Many relationships (1:*)

A one-to-many relationship means one row in a lookup/dimension table can be associated with multiple rows in a fact/detail table.

### Example A — Product and Orders

One product can appear in many orders. Each order row refers to one product.

`DimProduct[Product] (1) → Orders[Product] (*)`

### Example B — Calendar and Orders

One calendar date can have many orders. Each order row has one order date.

`Calendar[Date] (1) → Orders[OrderDate] (*)`

### Example C — Customer and Orders

One customer can place many orders. Each order belongs to one customer.

`Customers[CustomerID] (1) → Orders[CustomerID] (*)`

### Hands-on: create the Product dimension

This dimension uses genuine fields available in the supplied CSV.

1. Open **Home → Transform data** to enter Power Query Editor.
2. In the Queries list, right-click `Orders` and select **Reference**. Do not choose Duplicate for this exercise; Reference creates a new query based on the existing query.
3. Rename the new query to `DimProduct`.
4. Select only the `Product` and `Category` columns. Use **Home → Remove Columns → Remove Other Columns** if those two columns are selected.
5. Select both columns, then use **Home → Remove Rows → Remove Duplicates**. This keeps one row per Product/Category combination.
6. Sort by Product and inspect the result.
7. Check that each Product occurs only once. If one product appears with multiple categories, investigate the source before creating a key. Do not silently force a non-unique key.
8. Select **Home → Close & Apply**.
9. Go to **Model view**.
10. Drag `DimProduct[Product]` onto `Orders[Product]`.
11. Open the relationship properties and verify **One to many (1:*)**, with `DimProduct` on the one side.
12. Set **Cross-filter direction = Single** and make the relationship active.
13. Select **OK**.

### Check the relationship

1. Switch to Report view.
2. Add a Table visual.
3. Add `DimProduct[Category]` and the `[Total Sales]` measure.
4. Add another visual with `DimProduct[Product]` and `[Total Profit]`.
5. Select a product or category in one visual and observe whether the related visual responds.

**Expected behaviour:** A selection from the product dimension filters the order records and recalculates measures.

---

## 6. Many-to-Many relationships (*:*)

A many-to-many relationship means both related columns can contain repeated values. It should be used deliberately because it can make filter paths and totals difficult to reason about.

### Example A — Products and Promotions

One product can participate in multiple promotions, and each promotion can include multiple products.

### Example B — Students and Courses

One student can enrol in multiple courses, and one course can have multiple students.

### Example C — Salespeople and Territories

A salesperson can cover several territories, and each territory can have several salespeople.

### Recommended bridge-table pattern

Instead of directly connecting the two many-valued tables, create a bridge table containing one row for each valid pairing.

Example:

| StudentCourse bridge | |
|---|---|
| StudentID | CourseID |
| S01 | C01 |
| S01 | C02 |
| S02 | C01 |
| S03 | C03 |

Then create:

- `Students[StudentID] (1) → StudentCourse[StudentID] (*)`
- `Courses[CourseID] (1) → StudentCourse[CourseID] (*)`

### Hands-on bridge-table exercise

Use **Home → Enter data** to create three tables:

**Students**

| StudentID | StudentName |
|---|---|
| S01 | Asha |
| S02 | Kabir |
| S03 | Meera |

**Courses**

| CourseID | CourseName |
|---|---|
| C01 | Power BI |
| C02 | SQL |
| C03 | Python |

**StudentCourse**

| StudentID | CourseID |
|---|---|
| S01 | C01 |
| S01 | C02 |
| S02 | C01 |
| S03 | C03 |

Create the two one-to-many relationships from Students and Courses to StudentCourse. Keep Students-to-StudentCourse as Single. For this classroom demonstration, set the Courses-to-StudentCourse relationship to Both if needed so a filter can travel from Students through the bridge to Courses; use this selectively because bi-directional paths can create ambiguity in larger models. Add a table visual using StudentName and CourseName to explore the enrolments.

### Practical comparison

Try a direct many-to-many relationship in a separate copy of the exercise, then compare it with the bridge-table design. Observe how the bridge table makes the valid pairings explicit.

### Rule of thumb

Do not select many-to-many just to make a relationship error disappear. First ask why the supposed one-side key contains duplicates. Check whether you need to clean the key, create a dimension table, or introduce a bridge table.

---

## 7. Cardinality

Cardinality describes how many rows can match between two related tables.

| Cardinality | Meaning | Common example |
|---|---|---|
| One to one (1:1) | One row matches one row | Employee and one profile record |
| One to many (1:*) | One lookup row matches many detail rows | Product to order lines |
| Many to one (*:1) | Same relationship viewed from the fact-table side | Many orders point to one product |
| Many to many (*:*) | Both sides can contain duplicates | Students and courses |

### How to inspect cardinality in Power BI

1. Go to **Model view**.
2. Select the relationship line between two tables.
3. Open relationship properties by double-clicking the line, or choose **Manage relationships → Edit**.
4. Inspect the **Cardinality** dropdown.
5. Confirm that the unique dimension key is on the `1` side and the repeating fact key is on the `*` side.
6. Select **Cancel** if you were only inspecting the settings.

### Practical examples

- `DimProduct[Product]` to `Orders[Product]`: usually 1:* after checking Product is unique in DimProduct.
- `Calendar[Date]` to `Orders[OrderDate]`: 1:* because Calendar has one row per date and many orders can share a date.
- `Customers[CustomerID]` to `Orders[CustomerID]`: 1:* when each customer ID is unique in Customers and can repeat in Orders.
- `Students` to `Courses`: conceptually many-to-many; use the bridge-table pattern shown earlier.

### Diagnostic task

If Power BI proposes many-to-many for `DimProduct[Product]` and `Orders[Product]`, inspect `DimProduct`. Did you remove duplicate Product values? Are there spelling differences such as `Laptop` and `Laptop `? Clean the values and rebuild the dimension rather than accepting many-to-many without investigation.

---

## 8. Cross-filter direction

Cross-filter direction decides which related table can pass filters to the other table.

### Single direction

In a typical star schema, filters flow from a dimension table to a fact table.

`DimProduct → Orders`

When a viewer chooses Technology in the product dimension, the related order rows are filtered. Single direction is usually the clearest starting point for a star schema.

### Both directions (bi-directional)

Filters can travel in both directions across the relationship. This can be useful in specific models, but it can also create ambiguous filter paths and confusing results when there are several connected fact and dimension tables.

### Practical example A — Product filter

With a single-direction Product-to-Orders relationship, selecting a Category filters Orders. This is the normal product-analysis pattern.

### Practical example B — A case that may require both directions

A bridge-table scenario may sometimes require filters to travel through a particular path to let a selection on one dimension affect another dimension. Use bi-directional filtering only after understanding the full path and testing the result.

### How to change the setting

1. Open **Model view**.
2. Double-click the relationship line between `DimProduct` and `Orders`.
3. Find **Cross-filter direction**.
4. Select **Single** for the standard star-schema relationship.
5. Select **OK**.
6. Observe the arrow on the relationship line. A single arrow indicates one-way filter flow; two arrows indicate bi-directional flow.

### Experiment

1. Create a visual using `DimProduct[Category]` and `[Total Sales]`.
2. Create another visual using `Orders[Region]` and `[Total Sales]`.
3. Select a category and observe what updates.
4. Do not change to Both unless you have a specific requirement. If you test Both, note whether additional paths become ambiguous.

**Best practice:** Prefer single-direction dimension-to-fact filtering for a conventional star schema. Use Both selectively and document why it is necessary.

---

## 9. Active and inactive relationships

An **active relationship** is the default path Power BI uses to propagate filters. An **inactive relationship** is available for calculations that explicitly activate it, commonly with `USERELATIONSHIP`.

A solid relationship line in Model view represents an active relationship. A dashed line represents an inactive relationship.

### Example — Order Date and Ship Date

An order may have both an OrderDate and a ShipDate. A Calendar table could have two relationships to Orders:

- Calendar[Date] → Orders[OrderDate]
- Calendar[Date] → Orders[ShipDate]

Only one relationship between the same two tables can be active at a time. Most reports use OrderDate as the default, so the ShipDate relationship may remain inactive.

**Dataset limitation:** The supplied retail CSV includes `OrderDate`, but it does not include `ShipDate`. The following is a conceptual example. Do not report the generated date as an actual shipping date.

### Create an optional training ShipDate

1. Open **Transform data**.
2. Select the `Orders` query.
3. Choose **Add Column → Custom Column**.
4. Name the column `ShipDate_Practice`.
5. Enter this Power Query expression:

```powerquery
Date.AddDays([OrderDate], 2)
```

6. Set the new column's type to **Date**.
7. Select **Close & Apply**.

This assumes a fictional two-calendar-day shipping delay solely to demonstrate the relationship feature.

### Create the inactive relationship

1. In Model view, create a second relationship between `Calendar[Date]` and `Orders[ShipDate_Practice]`.
2. Keep the Calendar-to-OrderDate relationship active.
3. Clear **Make this relationship active** for the ShipDate_Practice relationship.
4. Confirm that the second relationship appears as a dashed line.

### Create a measure that uses the inactive relationship

Select the `Orders` table, choose **New measure**, and enter:

```dax
Sales by Practice Ship Date =
CALCULATE(
    [Total Sales],
    USERELATIONSHIP(Calendar[Date], Orders[ShipDate_Practice])
)
```

Use `Calendar[Date]` with this measure in a visual. It evaluates sales using the practice ShipDate relationship rather than the default OrderDate relationship.

### When should you use this pattern?

Use an inactive relationship when two date roles exist but you do not need both to act as independent slicers simultaneously. If users must compare Order Date and Ship Date independently on the same page, separate role-playing Calendar tables can be easier to use.

---

## 10. Star Schema

A **star schema** has a central fact table connected directly to multiple dimension tables. The diagram often looks like a star.

- Fact table: measurable events such as orders or sales lines.
- Dimension tables: descriptions used to filter and group those events.

### Retail example

```text
                  DimProduct
                       |
                       | 1-to-many
                       |
DimCustomerSegment -- Orders -- Calendar
                       |
                       |
                  DimLocation
```

The exact available dimensions depend on the source data. A common retail star schema could contain:

- `Orders` — order facts, keys, quantities, sales, cost, and profit.
- `DimProduct` — Product and Category.
- `Calendar` — Date, Month, Quarter, and Year.
- `DimCustomerSegment` — Segment values present in the file.
- `DimLocation` — Region, State, and City.

### Why is star schema useful?

- It gives report authors a predictable model.
- Dimensions are easy to use in slicers and chart axes.
- Measures are calculated over a central fact table.
- Relationships are easier to inspect.
- It reduces unnecessary duplication of descriptive columns in the fact table.

### Build a Location dimension from the CSV

1. Open **Home → Transform data**.
2. Right-click `Orders` and choose **Reference**.
3. Rename the query `DimLocation`.
4. Keep only `Region`, `State`, and `City`.
5. Select all three columns and choose **Remove Rows → Remove Duplicates**.
6. Check that each City maps consistently to one State and Region. Investigate any inconsistent location combinations.
7. Choose **Close & Apply**.
8. In Model view, create a relationship from the unique location combination to Orders. Since the source has no single CityKey, first create a combined key in both tables as shown below.

### Create a matching LocationKey in both queries

For the `Orders` query and the `DimLocation` query, create a Custom Column named `LocationKey`:

```powerquery
Text.Upper(Text.Trim([Region])) & "|" &
Text.Upper(Text.Trim([State])) & "|" &
Text.Upper(Text.Trim([City]))
```

In `DimLocation`, remove duplicates again based on `LocationKey`. In both queries, ensure the key uses the same formula and the same data-cleaning steps.

Then create:

`DimLocation[LocationKey] (1) → Orders[LocationKey] (*)`

Set Cross-filter direction to Single and make it active.

### Build a Segment dimension

1. In Power Query, right-click `Orders` and select **Reference**.
2. Rename it `DimCustomerSegment`.
3. Keep only `Segment`.
4. Remove duplicates.
5. Close & Apply.
6. In Model view, connect `DimCustomerSegment[Segment] (1)` to `Orders[Segment] (*)`.

This is a **Customer Segment dimension**, not an individual Customers table. It is the correct representation supported by the supplied CSV.

### Final model check

Your source-backed star schema should now have `Orders` in the centre, connected to `DimProduct`, `DimLocation`, `DimCustomerSegment`, and `Calendar`.

---

## 11. Snowflake Schema

A **snowflake schema** is a dimensional model where one or more dimensions are split into related sub-dimensions. It has more normalised dimension tables than a star schema.

### Example A — Product hierarchy

```text
DimCategory → DimSubcategory → DimProduct → Orders
```

A product belongs to a subcategory; a subcategory belongs to a category.

### Example B — Geography hierarchy

```text
DimRegion → DimState → DimCity → Orders
```

This separates region, state, and city into several tables rather than keeping all three columns in one `DimLocation` table.

### Star versus snowflake

| Star schema | Snowflake schema |
|---|---|
| Dimensions connect directly to the fact table | Some dimensions connect to other dimensions |
| Usually fewer joins/relationships | Usually more relationships |
| Often simpler for report authors | Can reduce repeated dimension attributes |
| Common first choice for Power BI semantic models | Useful when normalised dimension structures are needed |

### Practical comparison

Use the `DimLocation` table built in the Star Schema section as the star-style version.

To practise snowflaking, create three referenced queries:

1. `DimRegion`: keep Region and remove duplicates.
2. `DimState`: keep Region and State and remove duplicates.
3. `DimCity`: keep Region, State, City and remove duplicates.

Create matching keys such as `RegionKey`, `StateKey`, and `CityKey` in the relevant tables and fact table. Connect the hierarchy with one-to-many relationships, ensuring the key on each dimension side is unique.

Compare the two models by creating the same visual: Sales by City. In the star model, City comes from `DimLocation`. In the snowflake model, it comes from `DimCity` and filters through the dimension hierarchy.

**Design guidance:** Do not split every descriptive column into a new table automatically. Prefer a clear and maintainable model over unnecessary complexity.

---

## 12. Fact tables and dimension tables

### Fact table

A fact table records business events or observations. It usually contains:

- Foreign keys to dimensions.
- Numeric values that can be aggregated.
- A clearly defined grain.

In this exercise, `Orders` is the fact table. Its grain is one order record per row in the supplied training file. The source file's OrderID values identify the transaction records in this particular dataset.

Examples of fact-table measures:

- Quantity
- SalesAmount
- CostAmount
- ProfitAmount

### Dimension table

A dimension table describes the context of a business event. It usually contains:

- A unique key.
- Descriptive attributes.
- Fields used for filtering, grouping, and labelling.

Examples from the retail file:

- Product and Category
- Region, State, and City
- Segment
- Calendar Date, Month, Quarter, and Year

### Example A — Retail sales

- Fact: `Orders`
- Dimensions: `DimProduct`, `DimLocation`, `DimCustomerSegment`, `Calendar`

### Example B — Student attendance

- Fact: `Attendance` (one row per student per class meeting)
- Dimensions: `Student`, `Course`, `Instructor`, `Calendar`

### Example C — Inventory snapshot

- Fact: `InventorySnapshot` (quantity on hand at a defined point in time)
- Dimensions: `Product`, `Warehouse`, `Calendar`

### Grain: the most important fact-table question

Before modelling a fact table, complete this sentence:

> One row in this table represents ____________________.

Examples:

- One row per order.
- One row per order line.
- One row per daily product inventory snapshot.
- One row per customer payment.

Do not mix different grains in one fact table without a deliberate design. For example, order-level shipping charges and order-line product quantities may need separate handling if they are recorded at different grains.

### Exercise

For the supplied dataset, write down:

1. What one row represents.
2. Which fields are dimensions or keys.
3. Which fields are numeric facts.
4. Which fields should not be summed, such as OrderID.

---

## 13. Date tables (Calendar table)

A Calendar table contains one row for every date in a continuous range. It provides consistent Year, Quarter, Month, and Day fields for time-based analysis.

A good date table should have:

- A Date column with a Date data type.
- Unique dates.
- No blank dates.
- No gaps between dates in the range.
- A range that covers the dates required by the analysis.

### Why create a separate Calendar table?

Without a dedicated date dimension, each fact table might use its own date field and date grouping. A shared Calendar table provides consistent time filtering and supports common time-intelligence patterns.

### Create Calendar using DAX

1. Go to **Table view** or **Model view**.
2. Select **Modeling → New table** (in some releases, use the Table tools ribbon).
3. Enter the following DAX and press Enter:

```dax
Calendar =
CALENDAR(
    DATE(2025, 1, 1),
    DATE(2025, 12, 31)
)
```

The supplied practice file covers 2025. This creates a full-year calendar for the exercise. If the source date range changes, update the beginning and ending dates or use a dynamic version.

### Optional dynamic Calendar expression

If the model table is named `Orders`, use:

```dax
Calendar =
VAR FirstOrderDate = MINX(Orders, Orders[OrderDate])
VAR LastOrderDate = MAXX(Orders, Orders[OrderDate])
RETURN
    CALENDAR(
        DATE(YEAR(FirstOrderDate), 1, 1),
        DATE(YEAR(LastOrderDate), 12, 31)
    )
```

This expands the calendar to full years that contain the earliest and latest order dates in the data.

### Add Calendar columns

Select the Calendar table, then choose **Table tools → New column** for each formula.

**Year**

```dax
Year = YEAR(Calendar[Date])
```

**Quarter**

```dax
Quarter = "Q" & FORMAT(ROUNDUP(MONTH(Calendar[Date]) / 3, 0), "0")
```

**Month Number**

```dax
Month Number = MONTH(Calendar[Date])
```

**Month Name**

```dax
Month Name = FORMAT(Calendar[Date], "MMMM")
```

**Month Short**

```dax
Month Short = FORMAT(Calendar[Date], "MMM")
```

**Year Month**

```dax
Year Month = FORMAT(Calendar[Date], "MMM yyyy")
```

**YearMonth Sort**

```dax
YearMonth Sort = YEAR(Calendar[Date]) * 100 + MONTH(Calendar[Date])
```

**Day Number**

```dax
Day Number = DAY(Calendar[Date])
```

**Day Name**

```dax
Day Name = FORMAT(Calendar[Date], "dddd")
```

### Sort month names correctly

Month names are text, so alphabetical sorting may show April before February. Fix this:

1. Select `Calendar[Month Name]` in Data view.
2. Open **Column tools → Sort by column**.
3. Select `Month Number`.
4. To sort `Year Month`, select that column and sort by `YearMonth Sort`.

### Mark as date table

1. Select the `Calendar` table in the Data/Data pane.
2. Choose **Table tools → Mark as date table** or right-click the table and choose the equivalent command.
3. Select `Calendar[Date]` as the date column.
4. Confirm the selection.

Power BI validates that the date column is unique, has no blanks, and contains a continuous range.

### Create the relationship

1. Open Model view.
2. Drag `Calendar[Date]` onto `Orders[OrderDate]`.
3. Set Cardinality to **One to many (1:*)**.
4. Set Cross-filter direction to **Single**.
5. Ensure the relationship is active.
6. Confirm `1` appears on the Calendar side and `*` on the Orders side.

### Practical examples

**Example A — Sales by month**

- Axis: `Calendar[Year Month]`
- Values: `[Total Sales]`
- Sort the axis chronologically using `YearMonth Sort`.

**Example B — Profit by quarter**

- Axis: `Calendar[Quarter]`
- Values: `[Total Profit]`
- Add Year as a slicer if the model later includes multiple years.

**Example C — Orders by weekday**

- Axis: `Calendar[Day Name]`
- Values: `[Total Orders]`
- Sort Day Name by a weekday number column if you create one, so the order is Monday through Sunday rather than alphabetical.

### Quick quiz

Why should a dedicated Calendar table contain dates even on days when there were no orders? Because the calendar represents the complete date range, not only dates that happened to contain transactions. This allows consistent time filtering and displays missing-activity periods correctly.

---

## 14. Role-playing dimensions

A role-playing dimension is one dimension used in different ways by the same fact table.

### Example A — Calendar roles

A Sales fact table might have:

- OrderDate
- ShipDate
- DeliveryDate

All three columns describe dates, but they represent different business events. Calendar can therefore play the role of Order Calendar, Ship Calendar, or Delivery Calendar.

### Example B — Geography roles

A transaction table might contain:

- StoreCity
- CustomerCity
- DeliveryCity

A Geography dimension can play different roles for each column.

### Two common implementation options

**Option 1: One shared dimension with inactive relationships**

Use one active relationship and inactive alternatives. Measures can use `USERELATIONSHIP` to evaluate a specific role. This is helpful when users do not need simultaneous, independent slicers for each role.

**Option 2: Duplicate role-playing dimensions**

Create separate tables such as `Order Calendar`, `Ship Calendar`, and `Delivery Calendar`, each with an active relationship to its corresponding date column. This is often easier when users need to filter or compare multiple roles independently.

### Practical example — Order Date versus Practice Ship Date

Use the optional `ShipDate_Practice` column created in the Active and Inactive section. Create:

- `Sales by Order Date = [Total Sales]`
- `Sales by Practice Ship Date` using `USERELATIONSHIP` as shown earlier.

Place both measures in a table by Calendar Year Month. Compare the values. They may move between date buckets because the practice ship date was shifted by two days.

**Important:** The shifted date is fictional and exists only to practise role-playing dimensions. It is not evidence of actual delivery performance.

---

## 15. Understanding filter propagation

Filter propagation is the movement of filters through relationships in the model.

### Simple example

1. A user selects `Technology` from `DimProduct[Category]`.
2. The selection filters the matching rows in `DimProduct`.
3. The active relationship propagates the filter to matching rows in `Orders`.
4. Measures such as Total Sales and Total Profit recalculate for those order rows.
5. Visuals using those measures update.

### Practical test — Filter from Product to Orders

1. Create a slicer using `DimProduct[Category]`.
2. Create a Card using `[Total Sales]`.
3. Create a bar chart using `Orders[Region]` and `[Total Sales]`.
4. Select one category in the slicer.
5. Confirm the card and bar chart update.
6. Clear the selection and confirm the original values return.

### Practical test — Filter from Calendar to Orders

1. Add a slicer using `Calendar[Month Name]` or `Calendar[Date]`.
2. Add a line chart with `Calendar[Year Month]` and `[Total Sales]`.
3. Add a card using `[Total Profit]`.
4. Select a month or date range.
5. Confirm all visuals respond to the Calendar filter.

### Practical test — Segment to Orders

1. Add a slicer using `DimCustomerSegment[Segment]`.
2. Add a card using `[Total Orders]`.
3. Add a column chart with `DimProduct[Category]` and `[Total Sales]`.
4. Select `Corporate`, then `Consumer`, then `Small Business`.
5. Observe how the measures and charts change.

### What can break filter propagation?

- The relationship does not exist.
- The relationship is inactive.
- The relationship connects the wrong columns.
- The dimension-side key contains duplicates.
- The key columns use incompatible data types.
- The values do not match because of spaces, spelling, or different key formats.
- The visual uses an unrelated column/table.
- A bi-directional relationship creates an ambiguous filter path.

### Troubleshooting checklist

When a slicer does not filter a visual:

1. Confirm that the slicer field belongs to the expected dimension table.
2. Confirm that an active relationship connects the dimension to the fact table.
3. Check that the relationship has the right key columns and cardinality.
4. Check whether the key values match.
5. Select the visual and open **Format → Edit interactions** (or the equivalent ribbon command). Confirm the slicer is set to filter, not ignore, that visual.
6. Test with a simple Table visual before assuming the chart itself is the problem.

---

## 16. Build the retail model: end-to-end practical

This practical creates a star-style model from the actual CSV and then adds a clearly labelled fictional Customers exercise.

### Part A — Prepare the fact table

1. Open Power Query using **Home → Transform data**.
2. Keep the main query named `Orders`.
3. Confirm data types:
   - OrderID: Text
   - OrderDate: Date
   - MonthStart: Date
   - Region, State, City, Category, Product, Segment, Channel: Text
   - Quantity: Whole Number
   - UnitPrice, SalesAmount, UnitCost, CostAmount, ProfitAmount: Decimal Number or an appropriate fixed-decimal/currency type
4. Confirm no required key columns are blank.
5. Do not remove legitimate repeated products, cities, or segments from the fact table. Repetition is expected in transaction data.

### Part B — Create DimProduct

Follow the Product dimension walkthrough earlier. Keep `Product` and `Category`, remove duplicate rows, then check that Product is unique.

### Part C — Create DimLocation

Follow the Location dimension walkthrough. Create a combined `LocationKey` from Region, State, and City in both the fact and dimension queries. Remove duplicate LocationKey values from the dimension.

### Part D — Create DimCustomerSegment

Reference Orders, keep Segment, remove duplicates, rename to `DimCustomerSegment`.

### Part E — Create Calendar

Create the Calendar table using the DAX expression in the Date Tables section, add Year, Quarter, Month Number, Month Name, Year Month and sort columns, mark it as a date table, and relate it to Orders[OrderDate].

### Part F — Create the relationships

Create these active one-to-many relationships with single-direction filtering:

| One side (dimension) | Many side (fact) | Cardinality |
|---|---|---|
| `DimProduct[Product]` | `Orders[Product]` | 1:* |
| `DimLocation[LocationKey]` | `Orders[LocationKey]` | 1:* |
| `DimCustomerSegment[Segment]` | `Orders[Segment]` | 1:* |
| `Calendar[Date]` | `Orders[OrderDate]` | 1:* |

### Part G — Build core measures

Select the `Orders` table and choose **New measure**. Create each measure below. If your table has a different name, replace `Orders` with the exact name shown in the Data pane.

```dax
Total Sales =
SUM(Orders[SalesAmount])
```

```dax
Total Cost =
SUM(Orders[CostAmount])
```

```dax
Total Profit =
SUM(Orders[ProfitAmount])
```

```dax
Total Quantity =
SUM(Orders[Quantity])
```

```dax
Total Orders =
DISTINCTCOUNT(Orders[OrderID])
```

```dax
Profit Margin =
DIVIDE([Total Profit], [Total Sales], 0)
```

```dax
Average Order Value =
DIVIDE([Total Sales], [Total Orders], 0)
```

Format the monetary measures as currency in INR where appropriate, and format Profit Margin as a percentage. These are **measures**, not calculated columns: they respond to the filters in the report.

### Part H — Validate the model

1. Create a Card for Total Sales.
2. Create a Card for Total Profit.
3. Create a Table using Product, Category and Total Sales.
4. Create a Table using City, Region and Total Sales.
5. Add slicers for Calendar Year Month, Product Category, and Segment.
6. Select different values and verify that cards and tables update.
7. Save the PBIX file.

### Part I — Optional synthetic Customers table (training only)

This section exists because the supplied CSV has no actual CustomerID or customer-name fields. It demonstrates the mechanics of a `Customers (1) → Orders (*)` relationship, but the generated assignments are fictional. Do not use the results for real customer analytics.

**Step 1 — Add a clearly labelled practice CustomerID to Orders**

1. In Power Query, select the `Orders` query.
2. Select **Add Column → Custom Column**.
3. Name the new column `CustomerID_Practice`.
4. Enter:

```powerquery
"CUST-" &
Text.PadStart(
    Text.From(
        Number.Mod(
            Number.FromText(Text.AfterDelimiter([OrderID], "-")) - 1,
            12
        ) + 1
    ),
    3,
    "0"
)
```

5. Set the new column type to Text.
6. This formula assigns order records to 12 fictional customer IDs based on the numeric part of OrderID. It does not recover real customer identities.

**Step 2 — Create the fictional Customers table**

1. In Power Query or Power BI Desktop, select **Home → Enter data**.
2. Create columns `CustomerID_Practice` and `CustomerName_Practice`.
3. Enter these 12 rows:

| CustomerID_Practice | CustomerName_Practice |
|---|---|
| CUST-001 | Demo Customer 001 |
| CUST-002 | Demo Customer 002 |
| CUST-003 | Demo Customer 003 |
| CUST-004 | Demo Customer 004 |
| CUST-005 | Demo Customer 005 |
| CUST-006 | Demo Customer 006 |
| CUST-007 | Demo Customer 007 |
| CUST-008 | Demo Customer 008 |
| CUST-009 | Demo Customer 009 |
| CUST-010 | Demo Customer 010 |
| CUST-011 | Demo Customer 011 |
| CUST-012 | Demo Customer 012 |

4. Name the table `Customers_Practice` and select **Load**.

**Step 3 — Create the relationship**

1. Open Model view.
2. Drag `Customers_Practice[CustomerID_Practice]` onto `Orders[CustomerID_Practice]`.
3. Confirm Cardinality is **One to many (1:*)**.
4. Set Cross-filter direction to **Single** and make it active.
5. Create a Table visual with `Customers_Practice[CustomerName_Practice]` and `[Total Sales]`.
6. Add a customer slicer and test it.

**Interpretation:** This exercise demonstrates how a customer dimension filters orders. It does not represent actual customer behaviour because the customer assignments were invented for practice.

---

## Module 4 — Independent practice and review

### Exercise 1 — Product lookup

Create `DimProduct` from Orders. Ensure Product is unique. Build a bar chart of Total Sales by Product. Identify the product with the highest sales.

### Exercise 2 — Location lookup

Create `DimLocation` and a LocationKey. Build a table with Region, State, City, Total Sales and Total Profit. Sort by Total Sales descending.

### Exercise 3 — Calendar

Create a Calendar table with Year, Quarter, Month Number and Month Name. Mark it as a date table. Build a monthly sales line chart.

### Exercise 4 — Relationship diagnosis

Temporarily deactivate the Calendar-to-Orders relationship. Observe what happens to a Calendar slicer. Reactivate the relationship after the test.

### Exercise 5 — Bridge table

Build the Students, Courses and StudentCourse example. Confirm that one student can appear in several bridge rows and that one course can appear in several bridge rows.

### Exercise 6 — Model explanation

Write a short explanation of why the retail model uses `Orders` as a fact table and `DimProduct`, `DimLocation`, `DimCustomerSegment`, and `Calendar` as dimensions.

### Module 4 knowledge check

1. What is the purpose of a relationship?
2. What is the difference between a primary key and a foreign key?
3. Why is `Calendar[Date]` on the one side of a relationship with Orders?
4. What does 1:* mean?
5. Why is single-direction filtering commonly used in a star schema?
6. What is a bridge table?
7. What is the difference between an active and inactive relationship?
8. What does `USERELATIONSHIP` do?
9. What is the main difference between star and snowflake schemas?
10. Why should the grain of a fact table be defined?
11. Why does the supplied CSV not support analysis of individual real customers?
12. What does filter propagation mean?

---

# Module 5 — Data Visualization

## Module outcomes

By the end of this module, you should be able to:

1. Choose a visual based on a business question.
2. Build and format common Power BI charts.
3. Use maps, tables, matrix, cards, KPI and gauge visuals.
4. Build combo charts and small multiples.
5. Add slicers and configure visual interactions.
6. Create a complete sales performance dashboard.
7. Avoid misleading chart choices and unnecessary decoration.

## 1. Introduction to visualizations

A visualization converts data into a format that helps people recognise comparisons, patterns, proportions, trends, relationships, and exceptions.

A good visual should answer a clear business question. The chart type should be chosen after understanding the question, not before it.

### Five common analytical questions

| Business question | Visual family | Retail example |
|---|---|---|
| Which category is larger? | Comparison | Sales by Region bar chart |
| How has a metric changed over time? | Trend | Monthly Sales line chart |
| What share does each part contribute? | Part-to-whole | Sales by Channel donut chart |
| How are two numeric measures related? | Relationship | Quantity versus Sales scatter chart |
| Where are results happening? | Geography | Sales by City map |

### How to add any visual

1. Open **Report view**.
2. Click a blank area of the report canvas.
3. In the Visualizations or Build visual pane, select the required visual icon.
4. Drag fields from the Data pane into the visual's field wells, such as X-axis, Y-axis, Legend, Values, Details, Location, Size, or Tooltips.
5. Verify the aggregation. Numeric fields normally use Sum, Average, Count, or another aggregation depending on the question.
6. Select **Format visual** to edit title, labels, axes, legend, background, border, and other options.
7. Resize and move the visual on the canvas.

The exact names and position of field wells can vary by Power BI version and visual. Always check that the fields are assigned to the intended roles.

### First create or verify these measures

Use the measures created in Module 4:

- `[Total Sales]`
- `[Total Cost]`
- `[Total Profit]`
- `[Total Orders]`
- `[Total Quantity]`
- `[Profit Margin]`
- `[Average Order Value]`

Use measures for reusable calculations because they respond to slicers and filter context.

---

## 2. Bar charts

A bar chart uses horizontal bars to compare values across categories. It is especially useful when category labels are long or there are many categories.

### Use it for

- Sales by Region.
- Profit by Product.
- Sales by City.
- Orders by Channel.

### Practical A — Sales by Region

**Business question:** Which region generates the most revenue?

1. In Report view, click a blank area.
2. Select **Clustered bar chart**.
3. Drag `DimLocation[Region]` or `Orders[Region]` to the category/Y-axis field well. Prefer the dimension field in a modelled report.
4. Drag `[Total Sales]` to the X-axis/Values field well.
5. Open the visual's menu and sort by Total Sales in descending order.
6. In Format visual, turn on data labels if they are useful and readable.
7. Change the title to `Sales by Region`.

**Interpret:** The longest bar represents the region with the highest sales in the current filter context.

### Practical B — Profit by Product

1. Add another Clustered bar chart.
2. Put `DimProduct[Product]` on the category axis.
3. Put `[Total Profit]` on Values.
4. Sort descending.
5. Title it `Profit Contribution by Product`.

### Practical C — Orders by Channel

1. Add a bar chart.
2. Put `Orders[Channel]` on the category axis.
3. Put `[Total Orders]` on Values.
4. Title it `Orders by Sales Channel`.

### Practice challenge

Create `Sales by City` and use a Top N filter to show the top 10 cities by Total Sales. Find the Top N filter in the Filters pane for the selected visual, choose Top, enter 10, add `[Total Sales]` to the By value area, and apply the filter.

---

## 3. Column charts

A column chart uses vertical bars. It is useful for comparing a small or moderate number of categories, especially when categories are naturally ordered or labels are short.

### Practical A — Sales by Category

1. Select a **Clustered column chart**.
2. Put `DimProduct[Category]` on the X-axis.
3. Put `[Total Sales]` on the Y-axis/Values.
4. Sort by Total Sales descending.
5. Title it `Sales by Product Category`.

### Practical B — Profit by Region

1. Add another Clustered column chart.
2. Put `DimLocation[Region]` on X-axis.
3. Put `[Total Profit]` on Y-axis.
4. Turn on data labels if the chart remains uncluttered.

### Practical C — Monthly Orders

1. Add a column chart.
2. Put `Calendar[Year Month]` on X-axis.
3. Put `[Total Orders]` on Y-axis.
4. Confirm Year Month is sorted by `Calendar[YearMonth Sort]`.
5. Title it `Orders by Month`.

### Bar versus column

Choose a horizontal bar chart for long names or many categories. Choose a column chart for shorter categories or ordered time periods where vertical columns are easy to compare.

---

## 4. Line charts

A line chart displays a metric over an ordered sequence, usually time. It is one of the clearest ways to show a trend.

### Practical A — Monthly sales trend

**Business question:** Are sales increasing, decreasing, or fluctuating over the year?

1. Select **Line chart**.
2. Put `Calendar[Year Month]` on X-axis.
3. Put `[Total Sales]` on Y-axis.
4. Ensure X-axis is categorical or continuous as appropriate for the selected date field; use Year Month for distinct month labels.
5. Sort chronologically using `YearMonth Sort`.
6. Title it `Monthly Sales Trend`.

### Practical B — Sales versus Profit trend

1. Add a second line chart.
2. Put `Calendar[Year Month]` on X-axis.
3. Put `[Total Sales]` and `[Total Profit]` on Y-axis/Values.
4. Give the lines clear series names and use tooltips to show exact values.

### Practical C — Quantity trend

Use `[Total Quantity]` as the Y-axis to see whether revenue changes are accompanied by changes in units sold.

### Practice challenge

Add a Segment slicer. Compare the monthly trend for Consumer, Corporate, and Small Business. Write down one observation for each segment.

---

## 5. Area charts

An area chart is similar to a line chart, but the area below the line is filled. It emphasises the magnitude of a value over time. A stacked area chart can show how several categories contribute to the total over time.

### Practical A — Overall sales trend

1. Select **Area chart**.
2. Put `Calendar[Year Month]` on X-axis.
3. Put `[Total Sales]` on Y-axis.
4. Title it `Sales Volume Over Time`.

### Practical B — Sales by Segment over time

1. Select **Stacked area chart**.
2. Put `Calendar[Year Month]` on X-axis.
3. Put `[Total Sales]` on Y-axis.
4. Put `DimCustomerSegment[Segment]` in Legend.
5. Title it `Sales Mix by Segment Over Time`.

### Practical C — Channel contribution trend

Use `Orders[Channel]` as Legend and `[Total Sales]` as Values to understand how each channel contributes over time.

### Avoid this mistake

Do not use a stacked area chart with dozens of categories. Too many filled areas make it difficult to compare individual series. Use a line chart or filter to a smaller number of categories instead.

---

## 6. Pie charts

A pie chart shows how categories contribute to a whole. It works best when there are only a few categories and the values are non-negative parts of the same total.

### Practical A — Sales share by Channel

1. Select **Pie chart**.
2. Put `Orders[Channel]` in Legend/Category.
3. Put `[Total Sales]` in Values.
4. Turn on category and percentage labels if readable.
5. Title it `Share of Sales by Channel`.

### Practical B — Order share by Segment

1. Add another Pie chart.
2. Use `DimCustomerSegment[Segment]` as Legend.
3. Use `[Total Orders]` as Values.
4. Title it `Order Share by Segment`.

### Practical C — Sales share by Region

Use Region as Legend and Total Sales as Values. Compare it with the bar chart to see whether the percentage labels communicate the same result more clearly.

### Good practice

Use a pie chart only when a small number of categories are being compared. If there are many products or cities, a sorted bar chart is easier to read. Avoid 3D pie charts and avoid relying on similar slice colours.

---

## 7. Donut charts

A donut chart is a part-to-whole chart with a hole in the centre. It supports the same broad analysis as a pie chart. The hole can make space for a centre label or other design element, depending on the visual and format options.

### Practical A — Sales by Channel

1. Select **Donut chart**.
2. Put `Orders[Channel]` in Legend.
3. Put `[Total Sales]` in Values.
4. Turn on Detail labels and show category/value or percentage as appropriate.
5. Title it `Channel Contribution to Sales`.

### Practical B — Profit by Category

1. Add a Donut chart.
2. Put `DimProduct[Category]` in Legend.
3. Put `[Total Profit]` in Values.
4. Title it `Profit Mix by Category`.

### Practical C — Orders by Segment

Use Segment in Legend and Total Orders in Values.

### Pie versus donut

Both are used for part-to-whole comparisons. Choose the one that fits the report layout and remains easy to interpret. If the viewer needs precise comparisons between categories, a bar chart is usually better.

---

## 8. Treemap

A treemap displays categories as nested rectangles. The size of each rectangle represents a value, making it useful for hierarchical part-to-whole comparisons.

### Practical A — Sales by Category and Product

1. Select **Treemap**.
2. Put `DimProduct[Category]` into the Group/Category field well.
3. Put `DimProduct[Product]` into Details or the next hierarchy field, depending on the visual pane.
4. Put `[Total Sales]` into Values.
5. Title it `Sales by Category and Product`.

### Practical B — Profit by Product

Use Product as Group and Total Profit as Values. If Category is available as a parent group, include it to create a hierarchy.

### Practical C — Sales by Region and City

Use Region as the parent group, City as the detail group, and Total Sales as Values.

### Interpretation

Larger rectangles represent greater values. Use tooltips to inspect the exact sales or profit amount. Treemaps are useful for visual scanning, but they are not ideal for comparing many similarly sized rectangles precisely.

---

## 9. Waterfall chart

A waterfall chart shows how positive and negative values contribute to a starting value and produce an ending value. It is useful for explaining movement from one total to another.

### Business example

A management team wants to understand how revenue becomes profit:

- Start with Sales.
- Subtract Cost.
- Arrive at Profit.

The supplied dataset has SalesAmount, CostAmount and ProfitAmount. We can create a small disconnected bridge table for this explanation.

### Step 1 — Create a Waterfall Steps table

1. Select **Home → Enter data**.
2. Create one column named `Step`.
3. Enter three rows: `Sales`, `Cost`, `Profit`.
4. Name the table `WaterfallSteps` and select Load.

### Step 2 — Create the Waterfall Value measure

Select **New measure** and enter:

```dax
Waterfall Value =
SWITCH(
    SELECTEDVALUE(WaterfallSteps[Step]),
    "Sales", [Total Sales],
    "Cost", -[Total Cost],
    "Profit", [Total Profit]
)
```

### Step 3 — Build the chart

1. Select **Waterfall chart**.
2. Put `WaterfallSteps[Step]` on Category.
3. Put `[Waterfall Value]` on Y-axis/Values.
4. In the visual, right-click the Profit bar and select **Set as total** if that option is available in the current version.
5. Title it `How Sales Convert to Profit`.

### More business examples

- Opening cash balance → cash inflows → cash outflows → closing cash.
- Starting headcount → hires → exits → ending headcount.
- Starting inventory → purchases → sales/consumption → ending inventory.

**Important:** The `Cost` step is intentionally negative in this bridge measure. Do not use a positive cost value if the chart is intended to show cost reducing sales.

---

## 10. Funnel chart

A funnel chart shows values across sequential stages of a process. Values often decrease as records move through the stages.

### Practical business examples

- Recruitment: Applicants → Screening → Interview → Offer → Hired.
- Sales pipeline: Leads → Qualified → Proposal → Negotiation → Won.
- E-commerce: Product Views → Add to Cart → Checkout → Purchase.

**Dataset limitation:** The retail sales CSV contains completed order records, but it does not contain lead or conversion-stage events. Do not pretend that Channel or Segment is a funnel stage. Use a small separate practice table for this lesson.

### Create a sample sales pipeline table

1. Select **Home → Enter data**.
2. Create columns `Stage` and `LeadCount`.
3. Enter:

| Stage | LeadCount |
|---|---:|
| Leads | 1000 |
| Qualified | 600 |
| Proposal | 300 |
| Negotiation | 150 |
| Won | 75 |

4. Name the table `SalesPipelinePractice` and select Load.
5. Select the Funnel visual.
6. Put Stage in Category and LeadCount in Values.
7. Ensure the stage order follows the process. If needed, create a StageOrder column and use Sort by column.
8. Title it `Practice Sales Conversion Funnel`.

### Questions to answer

- How many leads did not become qualified?
- What percentage of leads became won deals?
- At which stage is the largest drop visible?

The counts are fictional training values, not values from the retail dataset.

---

## 11. Scatter chart

A scatter chart displays the relationship between two numeric values. Each point represents an observation or group. Bubble size can show a third numeric value.

### Practical A — Quantity versus Sales

1. Select **Scatter chart**.
2. Put `Orders[Quantity]` on X-axis.
3. Put `Orders[SalesAmount]` on Y-axis.
4. Put `Orders[ProfitAmount]` on Size if available.
5. Put `Orders[OrderID]` or `Orders[Product]` in Details/Values so the visual can distinguish points at the intended level.
6. Title it `Quantity versus Sales`.

### Practical B — Sales versus Profit by Product

1. Use Product as Details.
2. Use `[Total Sales]` on X-axis.
3. Use `[Total Profit]` on Y-axis.
4. Use `[Total Quantity]` on Size.
5. Title it `Product Sales and Profit Relationship`.

### Practical C — Price versus Quantity

Use UnitPrice as X-axis and Quantity as Y-axis, with Product or OrderID as the point detail. Investigate whether high-priced items tend to have lower quantities in the current sample.

### What to look for

- Positive relationship: as X increases, Y tends to increase.
- Negative relationship: as X increases, Y tends to decrease.
- Clusters: groups of observations with similar values.
- Outliers: points far away from the main group.

A scatter chart shows association, not proof that one variable causes another.

---

## 12. Maps and geographical visualizations

Maps help answer questions about where business activity occurs. Power BI map visuals may be subject to tenant settings, region availability, sign-in, and organisational policy. If a map visual is disabled in your environment, use the Table or bar-chart alternative and check the organisation's Power BI settings.

### Practical A — Sales by City

1. Select an enabled map visual, such as Azure Maps where available.
2. Drag `Orders[City]` to Location.
3. Add `Orders[State]` to a geographic context field such as State/Province if offered.
4. Add `[Total Sales]` to Size or the relevant value field.
5. Add Region and Category to Tooltips if available.
6. Title it `Sales by City`.

### Practical B — Sales by State

Use State as Location and Total Sales as Size or Color. Set the State column's Data category to **State or Province** in Column tools if the geocoding result is unclear.

### Practical C — Profit by City

Use City as Location and Total Profit as Size or Color. Add Total Sales to Tooltips to compare revenue and profit.

### Data-category preparation

1. Go to Data view.
2. Select the State column.
3. Open **Column tools → Data category**.
4. Choose **State or Province** where available.
5. Select the City column and choose **City** where available.
6. Ensure country context is set to India if the map visual exposes a Country/Region field. If it does not, include country in a prepared location label only if needed for disambiguation.

### Map validation

- A city name can exist in multiple states or countries. Use State and Country context to reduce ambiguity.
- Verify the plotted points. Do not assume a geocoding match is correct just because the map displays a marker.
- Use a bar chart when exact ranking or comparison matters more than geography.

---

## 13. Tables and Matrix visuals

### Table visual

A Table displays detailed rows and columns. Use it when the viewer needs to inspect values rather than compare a trend or pattern.

**Practical A — Order details**

1. Select **Table**.
2. Add `Orders[OrderID]`, `Orders[OrderDate]`, `DimProduct[Product]`, `Orders[Quantity]`, and `[Total Sales]`.
3. Rename the title to `Order Details`.
4. Sort by OrderDate or Total Sales.

**Practical B — Product performance**

Add Product, Category, Total Quantity, Total Sales, Total Cost, Total Profit and Profit Margin.

**Practical C — Location performance**

Add Region, State, City, Total Orders and Total Sales.

### Matrix visual

A Matrix is similar to a pivot table. It supports row and column hierarchies, subtotals, and drill-down.

**Practical A — Category by Region**

1. Select **Matrix**.
2. Put Category in Rows.
3. Put Region in Columns.
4. Put `[Total Sales]` in Values.
5. Expand or collapse row/column hierarchies if present.
6. Enable subtotals if useful.

**Practical B — Product hierarchy**

Put Category then Product in Rows, and Total Sales and Total Profit in Values. Use drill controls to move from category to product.

**Practical C — Monthly performance**

Put Year then Month Name in Rows, and Total Sales in Values. Use the Calendar dimension so months sort correctly.

### Table versus Matrix

- Use Table for a flat list of records or attributes.
- Use Matrix for grouped row/column summaries and hierarchical analysis.

---

## 14. Cards and KPI visuals

### Card visual

A Card displays one important number. It is useful for headline metrics at the top of a dashboard.

#### Practical A — Total Sales

1. Click a blank area in Report view.
2. Select **Card**.
3. Drag `[Total Sales]` into the card's data field.
4. Open Format visual and set the Title to `Total Sales`.
5. Format the measure as INR/currency and set an appropriate display unit (None, Thousands, Lakhs, or Millions) for readability.

#### Practical B — Total Profit

Create a second Card using `[Total Profit]` and title it `Total Profit`.

#### Practical C — Total Orders and Profit Margin

Create separate cards for `[Total Orders]` and `[Profit Margin]`. Format order count as a whole number and Profit Margin as a percentage.

### KPI visual

A KPI visual is designed to show the current value against a target and can include a trend axis.

#### Practical — Sales against a target

1. Create a new measure:

```dax
Sales Target Practice = 1000000
```

This is an illustrative classroom target of ₹10,00,000. It is not a target supplied in the CSV. Change it to a realistic agreed target when using a different dataset.

2. Select the **KPI** visual.
3. Put `[Total Sales]` in Indicator.
4. Put `Calendar[Date]` or `Calendar[Year Month]` in Trend axis.
5. Put `[Sales Target Practice]` in Target goals.
6. Title it `Sales versus Practice Target`.

### Card versus KPI

A Card shows a value. A KPI puts that value in the context of a target and, where configured, a trend. Do not imply a performance target exists in the data if it was manually created for practice.

---

## 15. Gauge charts

A Gauge displays progress towards a target within a defined minimum and maximum range.

### Practical A — Sales target progress

Use the `Sales Target Practice` measure created earlier.

1. Select the **Gauge** visual.
2. Add `[Total Sales]` to Value.
3. Add `[Sales Target Practice]` to Target value.
4. Set Minimum to 0.
5. Set Maximum to 1,200,000 or another range suitable for the chosen practice target.
6. Title it `Sales Target Progress`.

### Practical B — Profit target

Create a separate measure such as:

```dax
Profit Target Practice = 150000
```

This is a fictional learning target. Add Total Profit as Value and Profit Target Practice as Target value.

### Practical C — Quantity target

Create a practice quantity target appropriate to the current sample and use Total Quantity as Value.

### Gauge design warning

A gauge is useful for a small number of headline targets. It is not a good replacement for a detailed trend chart or category comparison. Always label the target and range clearly.

---

## 16. Combo charts

A combo chart displays two related measures using columns and a line. It is useful when comparing values with different scales or showing a secondary metric alongside a primary metric.

### Practical A — Sales and Profit by Month

1. Select **Line and clustered column chart**.
2. Put `Calendar[Year Month]` on the X-axis.
3. Put `[Total Sales]` in Column Y-axis.
4. Put `[Total Profit]` in Line Y-axis.
5. Sort Year Month by YearMonth Sort.
6. Title it `Monthly Sales and Profit`.

### Practical B — Sales and Profit Margin by Category

1. Select a Line and clustered column chart.
2. Put Category on X-axis.
3. Put Total Sales in Column Y-axis.
4. Put Profit Margin in Line Y-axis.
5. Turn on secondary axis for the percentage line if the scale requires it.
6. Title it `Sales and Profit Margin by Category`.

### Practical C — Quantity and Sales by Product Category

Use Total Quantity for columns and Total Sales for the line. This helps compare unit volume with revenue.

### Important

A combo chart can be misleading if the two axes are not labelled or if the scales are hard to compare. Make sure the line and column measures are clearly identified.

---

## 17. Small multiples

Small multiples split one visual into several smaller panels, one for each value of a category. Each panel uses the same visual type and makes comparisons between groups easier.

### Practical A — Monthly sales by Region

1. Select a Line chart.
2. Put Calendar Year Month on X-axis.
3. Put Total Sales on Y-axis.
4. Put Region into the **Small multiples** field well.
5. Title it `Monthly Sales Trend by Region`.

### Practical B — Sales by Category and Channel

1. Select a Clustered column chart.
2. Put Category on X-axis.
3. Put Total Sales on Y-axis.
4. Put Channel in Small multiples.
5. Title it `Category Sales by Channel`.

### Practical C — Profit by Segment

Use Product Category on X-axis, Total Profit on Y-axis, and Segment in Small multiples.

### Good practice

Keep the number of panels manageable. Too many small multiples make each chart too small to read. Use consistent scales when the goal is direct comparison between panels.

---

## 18. Choosing the correct chart for a business problem

Start with the question, then choose the visual.

| Business question | Recommended visual | Retail field example |
|---|---|---|
| Which region has the highest sales? | Bar chart | Region + Total Sales |
| Which category has the highest profit? | Column or bar chart | Category + Total Profit |
| How did sales change month by month? | Line chart | Year Month + Total Sales |
| How do segments contribute to monthly sales? | Stacked area or stacked column | Year Month + Total Sales + Segment |
| What share of sales comes from each channel? | Donut or pie (few categories only) | Channel + Total Sales |
| How are sales split between categories and products? | Treemap | Category + Product + Total Sales |
| What explains the movement from sales to profit? | Waterfall | Sales, negative Cost, Profit |
| How many leads reach each pipeline stage? | Funnel | Stage + LeadCount |
| Are quantity and sales related? | Scatter chart | Quantity + SalesAmount |
| Which cities generate the most revenue geographically? | Map, with a bar-chart alternative | City + State + Total Sales |
| What are exact transaction details? | Table | OrderID + Date + Product + Sales |
| How do categories perform across regions? | Matrix | Category rows + Region columns + Total Sales |
| What is the headline revenue? | Card | Total Sales |
| Are we meeting a target? | KPI or Gauge | Total Sales + Target |
| How do sales and profit move together? | Combo chart | Month + Sales columns + Profit line |
| How do trends differ by region? | Small multiples | Month + Sales + Region panels |

### Chart selection rules

- Comparison: bar or column.
- Time trend: line or area.
- Part-to-whole: stacked chart, treemap, or pie/donut for a few categories.
- Process stages: funnel.
- Contribution from positive and negative steps: waterfall.
- Relationship between numeric values: scatter.
- Geographic pattern: map.
- Exact detail: table.
- Cross-tabulated summary: matrix.
- Single headline metric: card.
- Performance against a target: KPI or gauge.

### Common visualization mistakes

1. Using a pie chart with too many categories.
2. Using a line chart for unrelated categories without a meaningful order.
3. Using 3D effects that distort visual comparison.
4. Showing too many data labels and making the report crowded.
5. Using red/green alone to communicate status without considering accessibility.
6. Starting an axis at a misleading value when bar lengths are used for comparison.
7. Combining measures with very different units without a clearly labelled secondary axis.
8. Using a map when a sorted bar chart would answer the ranking question more clearly.
9. Displaying raw IDs as sums.
10. Using a field from a disconnected table without understanding its filter behaviour.

---

# Complete Practical Project — Retail Sales Performance Dashboard

## Business scenario

A retail company wants a single report that helps managers review revenue, profitability, order volume, product performance, regional performance, and channel contribution.

Your job is to build a multi-page interactive dashboard using the model from Module 4.

## Dashboard requirements

Create three report pages:

1. **Executive Overview** — headline KPIs and major trends.
2. **Product and Channel Analysis** — category, product, and sales-channel performance.
3. **Regional Analysis** — region, state, city, and geography.

## Page 1 — Executive Overview

### Step 1 — Create the page

1. Open Report view.
2. Rename the first page tab to `Executive Overview`.
3. Save the PBIX.

### Step 2 — Add headline KPI cards

Create four Card visuals:

- Total Sales → `[Total Sales]`
- Total Profit → `[Total Profit]`
- Total Orders → `[Total Orders]`
- Profit Margin → `[Profit Margin]`

Give every card a clear title. Format monetary numbers as INR and margin as a percentage.

### Step 3 — Add the monthly sales trend

1. Add a Line chart.
2. X-axis: `Calendar[Year Month]`.
3. Y-axis: `[Total Sales]`.
4. Sort by `Calendar[YearMonth Sort]`.
5. Title: `Monthly Sales Trend`.

### Step 4 — Add sales by region

1. Add a Clustered bar chart.
2. Category axis: `DimLocation[Region]`.
3. Values: `[Total Sales]`.
4. Sort descending.
5. Title: `Sales by Region`.

### Step 5 — Add channel contribution

1. Add a Donut chart.
2. Legend: `Orders[Channel]`.
3. Values: `[Total Sales]`.
4. Title: `Sales Contribution by Channel`.

### Step 6 — Add slicers

Add these slicers:

- `Calendar[Year Month]` or `Calendar[Date]`
- `DimLocation[Region]`
- `DimProduct[Category]`
- `DimCustomerSegment[Segment]`

Arrange the slicers together so users can find them easily.

### Step 7 — Test visual interactions

1. Select a Region slicer value.
2. Check that all relevant cards and charts update.
3. Select a Category.
4. Check that the trend and other visuals update.
5. Clear all slicer selections and make sure the report returns to the full-data view.
6. If a visual does not respond, select the slicer and use **Format → Edit interactions** to inspect whether that visual is set to Filter, Highlight, or None.

## Page 2 — Product and Channel Analysis

### Step 1 — Add a new page

Select the plus (+) beside the page tabs and rename the page `Product and Channel Analysis`.

### Step 2 — Build visuals

Create these visuals:

1. Clustered bar: Product by Total Sales.
2. Clustered column: Category by Total Profit.
3. Treemap: Category and Product by Total Sales.
4. Donut: Channel by Total Orders.
5. Matrix: Category rows, Channel columns, Total Sales values.
6. Combo chart: Year Month on X-axis, Total Sales columns, Total Profit line.

### Step 3 — Add slicers

Add Category, Channel, and Year Month slicers. Test each visual.

### Step 4 — Business questions

- Which product has the highest sales?
- Which category has the highest total profit?
- Does the channel with the most orders also have the highest sales?
- Which product/category combinations contribute most to revenue?
- Does profit follow the same monthly trend as sales?

Do not assume the answer before inspecting the report.

## Page 3 — Regional Analysis

### Step 1 — Add a new page

Create a new page named `Regional Analysis`.

### Step 2 — Build visuals

1. Bar chart: Region by Total Sales.
2. Column chart: State by Total Profit.
3. Map (if available): City as Location, Total Sales as Size.
4. Table: Region, State, City, Total Orders, Total Sales, Total Profit.
5. Matrix: Region rows, City columns, Total Sales values.
6. Card: Total Sales for the current filter context.

### Step 3 — Add slicers

Add Region, State, and Category slicers. Test the map and table interactions.

### Step 4 — Business questions

- Which region leads in revenue?
- Which city contributes the most sales?
- Are the highest-sales locations also the highest-profit locations?
- Does one category dominate a particular region?

## Dashboard design checklist

- Give each page a clear title.
- Keep the same font style and number format across visuals.
- Align visuals and use a consistent grid.
- Place important KPI cards near the top.
- Use slicers consistently across pages.
- Avoid overcrowding the page.
- Use meaningful visual titles that state what is being measured.
- Use tooltips for extra detail instead of placing every field on the canvas.
- Check all labels, axes, and number formats.
- Verify that all measures respond correctly to slicers.
- Save the report before making major design changes.

---

# Additional Practical Challenges

## Challenge 1 — Executive question round

Build a page that answers:

1. What is Total Sales?
2. What is Total Profit?
3. What is Profit Margin?
4. Which region has the highest sales?
5. Which product category has the highest profit?
6. Which channel has the largest sales contribution?
7. Which month has the highest sales?

Use the visual that best answers each question. Add a short text box with three evidence-based observations.

## Challenge 2 — What changed after filtering?

1. Record the Total Sales value with no filters.
2. Select one region and record the value.
3. Select one category and record the value.
4. Select one segment and record the value.
5. Clear filters.
6. Explain why the measure changes when filter context changes.

## Challenge 3 — Build two versions of the same report

Build one version using a flat Orders table and another using the star schema. Compare how you locate fields, add slicers, maintain the model, and explain the data structure.

## Challenge 4 — Choose the chart

For each question, choose a visual and explain why:

- Which city ranks first by revenue?
- Is monthly sales trending upwards?
- What percentage of orders use the Online channel?
- Which products have high sales but low profit?
- How does sales composition change across segments?
- What is the contribution of cost to sales-to-profit movement?
- How many deals pass through each pipeline stage?

## Challenge 5 — Dashboard review

Ask another learner to use the dashboard without your explanation. Observe whether they can answer the business questions using the page titles, chart labels, filters, and tooltips. Improve any confusing visual.

---

# DAX and Modeling Reference

## Core retail measures

```dax
Total Sales =
SUM(Orders[SalesAmount])
```

```dax
Total Cost =
SUM(Orders[CostAmount])
```

```dax
Total Profit =
SUM(Orders[ProfitAmount])
```

```dax
Total Quantity =
SUM(Orders[Quantity])
```

```dax
Total Orders =
DISTINCTCOUNT(Orders[OrderID])
```

```dax
Profit Margin =
DIVIDE([Total Profit], [Total Sales], 0)
```

```dax
Average Order Value =
DIVIDE([Total Sales], [Total Orders], 0)
```

## Calendar table

```dax
Calendar =
CALENDAR(
    DATE(2025, 1, 1),
    DATE(2025, 12, 31)
)
```

## Calendar columns

```dax
Year = YEAR(Calendar[Date])
```

```dax
Quarter = "Q" & FORMAT(ROUNDUP(MONTH(Calendar[Date]) / 3, 0), "0")
```

```dax
Month Number = MONTH(Calendar[Date])
```

```dax
Month Name = FORMAT(Calendar[Date], "MMMM")
```

```dax
Year Month = FORMAT(Calendar[Date], "MMM yyyy")
```

```dax
YearMonth Sort = YEAR(Calendar[Date]) * 100 + MONTH(Calendar[Date])
```

## Practice targets (fictional)

```dax
Sales Target Practice = 1000000
```

```dax
Profit Target Practice = 150000
```

## Inactive relationship example

```dax
Sales by Practice Ship Date =
CALCULATE(
    [Total Sales],
    USERELATIONSHIP(Calendar[Date], Orders[ShipDate_Practice])
)
```

## Waterfall example

```dax
Waterfall Value =
SWITCH(
    SELECTEDVALUE(WaterfallSteps[Step]),
    "Sales", [Total Sales],
    "Cost", -[Total Cost],
    "Profit", [Total Profit]
)
```

---

# Common Problems and Fixes

| Problem | Possible reason | What to check |
|---|---|---|
| Every product shows the same sales total | Relationship missing, inactive, or wrong key | Check Product-to-Orders relationship and visual fields |
| Power BI suggests many-to-many unexpectedly | Dimension key contains duplicates | Remove duplicates only after checking the source meaning |
| Calendar slicer does not filter Orders | Date relationship missing/inactive or data types differ | Check Calendar[Date] and Orders[OrderDate] |
| Month names sort alphabetically | Month Name is text | Sort Month Name by Month Number |
| Monthly chart is not chronological | Year Month has no sort column | Sort Year Month by YearMonth Sort |
| Map places a city in the wrong state | Ambiguous city name/geocoding | Include State/Country context and validate locations |
| Total Orders is too high | Count used instead of distinct count, or grain misunderstood | Use DISTINCTCOUNT(OrderID) when appropriate |
| Profit is incorrect | Data type, aggregation, or source calculation issue | Compare ProfitAmount with SalesAmount minus CostAmount |
| Slicer does not affect one visual | Visual interaction set to None, or disconnected table | Check Edit interactions and relationships |
| Relationship cannot be created | Different data types or duplicate key on the one side | Match types and validate uniqueness |
| Waterfall cost increases the total | Cost is positive in the bridge measure | Use negative Total Cost for the Cost step |
| Funnel stages appear in the wrong order | Stage text is sorted alphabetically | Add a StageOrder column and Sort by column |
| KPI target appears unrealistic | Classroom target is only an example | Replace it with an agreed business target |

---

# Final Assessment

## Part A — Modeling

1. Build a star schema from Orders, Product, Location, Segment, and Calendar.
2. Explain the grain of Orders.
3. Identify primary keys and foreign keys.
4. Create one-to-many relationships with single-direction filtering.
5. Build a bridge-table example for a many-to-many scenario.
6. Demonstrate one inactive relationship and use USERELATIONSHIP in a measure.
7. Explain the difference between star and snowflake schemas.
8. Explain why the generated Customers_Practice table is not genuine customer data.

## Part B — Visualization

1. Create Sales by Region as a bar chart.
2. Create Sales by Category as a column chart.
3. Create a Monthly Sales Trend line chart.
4. Create a Sales by Segment area chart.
5. Create a Channel contribution pie or donut chart.
6. Create a Category/Product treemap.
7. Create a Sales-to-Profit waterfall chart.
8. Create a practice Sales Pipeline funnel.
9. Create a Quantity versus Sales scatter chart.
10. Create a Sales by City map if enabled.
11. Create an Order Details table and Category-by-Region matrix.
12. Create Total Sales, Total Profit, Total Orders, and Profit Margin cards.
13. Create one KPI or Gauge against a clearly labelled practice target.
14. Create a Sales and Profit combo chart.
15. Create a monthly Sales small-multiple chart by Region.

## Part C — Dashboard

Build the three-page Retail Sales Performance Dashboard and confirm that the slicers behave consistently across the report.

## Submission checklist

- [ ] PBIX file saved as `Retail_Sales_Performance_Dashboard.pbix`.
- [ ] Model contains a clear fact table and dimension tables.
- [ ] Relationships use the correct keys and cardinality.
- [ ] Calendar table is complete, marked appropriately, and sorted correctly.
- [ ] Measures use suitable aggregation and formatting.
- [ ] All required visuals are present.
- [ ] Slicers filter the intended visuals.
- [ ] Dashboard titles and labels are meaningful.
- [ ] Synthetic customer IDs, practice ShipDate, and practice targets are labelled as fictional.
- [ ] Three evidence-based business observations are included.

---

# Official learning resources

Use these Microsoft Learn pages for additional explanations and screenshots. Power BI interface labels can change between releases, so use the official pages alongside this workbook.

- [Model relationships in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand)
- [Create and manage relationships in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships)
- [Understand star schema and the importance for Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
- [Design guidance for date tables in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables)
- [Set and use date tables in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-date-tables)
- [Overview of visualizations in Power BI](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-types-for-reports-and-q-and-a)
- [Overview of slicers in Power BI](https://learn.microsoft.com/en-us/power-bi/desktop-slicers)

---

# End of Workbook

You have completed the core learning path for Data Modeling, Relationships, and Data Visualization. The next step is to practise explaining not only **how** a report was built, but also **why** each model and visual was selected to answer a business question.

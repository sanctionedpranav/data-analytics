SQL JOINS – STUDENT PRACTICAL GUIDE
MySQL 8.x | Introduction to Joins | Relationships Between Tables | Practical Join Questions

======================================================================
CONTENTS
======================================================================
1. What is a SQL JOIN?
2. Why do we need JOINs?
3. Practice database – create tables and sample data
4. Understanding table relationships
5. JOIN syntax and table aliases
6. INNER JOIN
7. LEFT JOIN (LEFT OUTER JOIN)
8. RIGHT JOIN (RIGHT OUTER JOIN)
9. FULL OUTER JOIN – MySQL workaround
10. CROSS JOIN
11. SELF JOIN
12. Joining more than two tables
13. ON versus WHERE in JOIN queries
14. Handling NULL values in JOIN results
15. One-to-one, one-to-many and many-to-many relationships
16. Common JOIN mistakes and performance practices
17. Practical business questions with solutions
18. Student practice questions
19. Student practice solutions
20. Quick revision sheet
21. Final business challenge – e-commerce report

======================================================================
1. WHAT IS A SQL JOIN?
======================================================================

A JOIN is used to combine related rows from two or more tables using a
common column or a matching condition.

In MySQL, writing JOIN without specifying INNER, LEFT or RIGHT is equivalent
to writing INNER JOIN in the common join syntax used in this guide.

A relational database usually stores different types of information in
separate tables. For example, customer details are stored in a customers
table, while purchase details are stored in an orders table.

If we want to display a customer's name together with their order
information, we need to combine the related records. A JOIN allows us
to do this.

Example requirement:
"Display every order along with the name of the customer who placed it."

The customers table may contain:

customer_id | customer_name
------------|--------------
1           | Asha
2           | Rohan
3           | Meera

The orders table may contain:

order_id | customer_id | order_status
---------|-------------|-------------
1001     | 1           | Completed
1002     | 2           | Pending
1003     | 1           | Completed

The customer_id column connects the two tables.

The combined result should look like:

order_id | customer_name | order_status
---------|---------------|-------------
1001     | Asha          | Completed
1002     | Rohan         | Pending
1003     | Asha          | Completed

The name Asha appears twice because Asha has placed two orders.
This is expected: one customer can have multiple orders.

WHY IS JOIN NECESSARY?
- It allows related information to be retrieved from separate tables.
- It avoids repeatedly storing the same customer or department details.
- It supports business reports that need information from multiple tables.
- It helps analysts answer questions involving customers, orders, products,
  employees, departments, payments and other connected information.
- It allows a normalized database to be queried as a meaningful combined
  result without permanently merging all the tables.

A JOIN does not normally create a new permanent table. It produces a result
set for the query. A permanent table is created only when a separate command
such as CREATE TABLE ... AS SELECT is used.

======================================================================
2. WHY DO WE NEED JOINS? A BUSINESS EXAMPLE
======================================================================

Imagine an online shopping company. It stores information in separate
business tables:

customers  – information about customers
orders     – information about orders
products   – information about products
order_items– products included in each order
payments   – payment details for orders

If all information were stored in one large table, customer names, phone
numbers and addresses could be repeated in many order records. Product names
and prices could also be repeated for every purchase.

This creates problems:
1. Repeated information increases storage and maintenance work.
2. Updating a customer address in many rows can lead to inconsistent data.
3. Inserting a customer before the customer has placed an order becomes
   difficult in a badly designed single table.
4. Deleting an order should not require deleting the customer's details.
5. Reports often need information from several business areas.

A relational database stores these details in separate but connected tables.
JOINs bring the related information together whenever it is required.

======================================================================
3. PRACTICE DATABASE – CREATE THE TABLES AND SAMPLE DATA
======================================================================

All examples in this guide use one MySQL practice database named
join_practice_db.

The database contains two connected business areas:

A. Employee and department data
   departments -> employees
   employees may also refer to another employee as their manager.

B. E-commerce data
   customers -> orders -> order_items <- products
                         |
                         v
                      payments

Run the setup script below once before executing the JOIN examples.

IMPORTANT RESET INFORMATION:
The setup script drops only the sample tables listed below and recreates
them. Running it again deletes changes made to these sample tables. Do not
run it against a real or shared business database.

------------------------------
3A. CREATE AND SELECT DATABASE
------------------------------

CREATE DATABASE IF NOT EXISTS join_practice_db;
USE join_practice_db;

WHAT IT DOES:
CREATE DATABASE creates the practice database if it does not already exist.
USE selects the database in which the following unqualified table commands
will run.

WHY IT IS NECESSARY:
Every practice table needs a database in which it can be stored.

------------------------------
3B. RESET THE PRACTICE TABLES
------------------------------

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

WHAT IT DOES:
DROP TABLE removes a table and its data. IF EXISTS prevents an error when a
table does not currently exist.

WHY IT IS NECESSARY:
This makes the sample setup repeatable. Child tables are dropped before
parent tables so existing foreign-key relationships do not block the reset.

------------------------------
3C. CREATE DEPARTMENTS TABLE
------------------------------

CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50) NOT NULL UNIQUE,
    location VARCHAR(50)
) ENGINE = InnoDB;

WHAT IT DOES:
Creates a table that stores each department once.

WHY IT IS NECESSARY:
Department details should be maintained separately instead of repeating
the full department name in every employee record.

------------------------------
3D. CREATE EMPLOYEES TABLE
------------------------------

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    department_id INT NULL,
    manager_id INT NULL,
    job_title VARCHAR(60),
    salary DECIMAL(10,2),
    hire_date DATE,
    CONSTRAINT fk_employee_department
        FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
) ENGINE = InnoDB;

WHAT IT DOES:
Creates employee records. department_id references departments. manager_id
will refer to another employee in the same employees table.

WHY IT IS NECESSARY:
The employee table stores employee-specific information. Department and
manager information can be retrieved using JOINs when required.

------------------------------
3E. CREATE CUSTOMERS TABLE
------------------------------

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE,
    city VARCHAR(60),
    signup_date DATE
) ENGINE = InnoDB;

WHAT IT DOES:
Stores each customer's details once.

WHY IT IS NECESSARY:
Customer information should not need to be repeated in every order row.

------------------------------
3F. CREATE ORDERS TABLE
------------------------------

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    order_status VARCHAR(30) NOT NULL,
    CONSTRAINT fk_order_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
) ENGINE = InnoDB;

WHAT IT DOES:
Stores order-level information. customer_id identifies the customer who
placed the order.

WHY IT IS NECESSARY:
One customer can place many orders. The customer details remain in one table,
while each purchase is stored as a separate order.

------------------------------
3G. CREATE PRODUCTS TABLE
------------------------------

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    unit_price DECIMAL(10,2) NOT NULL
) ENGINE = InnoDB;

WHAT IT DOES:
Stores product information independently from order information.

WHY IT IS NECESSARY:
The same product can appear in many orders. Storing product details once
avoids unnecessary repetition.

------------------------------
3H. CREATE ORDER_ITEMS TABLE
------------------------------

CREATE TABLE order_items (
    order_item_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    sale_price DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_item_order
        FOREIGN KEY (order_id)
        REFERENCES orders(order_id),
    CONSTRAINT fk_item_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id)
) ENGINE = InnoDB;

WHAT IT DOES:
Stores the individual products included in each order.

WHY IT IS NECESSARY:
One order can contain several products, and one product can appear in many
orders. order_items connects orders and products and stores details such as
quantity and the price charged at the time of sale.

------------------------------
3I. CREATE PAYMENTS TABLE
------------------------------

CREATE TABLE payments (
    payment_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    payment_date DATE,
    payment_amount DECIMAL(10,2) NOT NULL,
    payment_status VARCHAR(30) NOT NULL,
    CONSTRAINT fk_payment_order
        FOREIGN KEY (order_id)
        REFERENCES orders(order_id)
) ENGINE = InnoDB;

WHAT IT DOES:
Stores payment attempts or payment records related to orders.

WHY IT IS NECESSARY:
Order information and payment information describe different business
activities and can be stored separately.

------------------------------
3J. INSERT DEPARTMENTS
------------------------------

INSERT INTO departments
(department_id, department_name, location)
VALUES
(1, 'IT', 'Delhi'),
(2, 'HR', 'Mumbai'),
(3, 'Analytics', 'Delhi'),
(4, 'Finance', 'Pune'),
(5, 'Marketing', 'Bengaluru');

WHAT IT DOES:
Adds five department records.

WHY IT IS NECESSARY:
These records provide the parent department information referenced by
employees.

------------------------------
3K. INSERT EMPLOYEES
------------------------------

INSERT INTO employees
(employee_id, employee_name, department_id, manager_id,
 job_title, salary, hire_date)
VALUES
(101, 'Rahul Sharma', 1, NULL, 'IT Manager', 90000, '2021-04-12'),
(102, 'Priya Verma', 2, 101, 'HR Executive', 52000, '2022-01-10'),
(103, 'Aman Gupta', 3, 101, 'Data Analyst', 75000, '2022-06-15'),
(104, 'Neha Singh', 1, 103, 'Frontend Developer', 68000, '2023-03-20'),
(105, 'Karan Mehta', 4, 101, 'Accountant', 80000, '2020-11-05'),
(106, 'Simran Kaur', 2, 102, 'HR Associate', 48000, '2024-02-18'),
(107, 'Vikram Rao', NULL, 101, 'Business Consultant', 60000, '2023-08-01');

WHAT IT DOES:
Adds seven employees. Vikram has no department assigned. Rahul has no
manager because he is at the top of this sample reporting structure.

WHY IT IS NECESSARY:
The sample includes both matching and non-matching department/manager values
so that INNER JOIN, LEFT JOIN and SELF JOIN can be understood.

Add the self-referencing foreign key after the employee records exist:

ALTER TABLE employees
ADD CONSTRAINT fk_employee_manager
FOREIGN KEY (manager_id)
REFERENCES employees(employee_id);

WHAT IT DOES:
Requires every non-NULL manager_id to identify an existing employee.

WHY IT IS NECESSARY:
It protects the manager relationship from referencing an employee who does
not exist.

------------------------------
3L. INSERT CUSTOMERS
------------------------------

INSERT INTO customers
(customer_id, customer_name, email, city, signup_date)
VALUES
(1, 'Asha Mehta', 'asha@example.com', 'Delhi', '2025-01-10'),
(2, 'Rohan Kapoor', 'rohan@example.com', 'Mumbai', '2025-02-15'),
(3, 'Meera Iyer', 'meera@example.com', 'Delhi', '2025-03-20'),
(4, 'Kabir Khan', 'kabir@example.com', 'Jaipur', '2025-04-05'),
(5, 'Zoya Ali', 'zoya@example.com', 'Pune', '2025-05-12'),
(6, 'Dev Malhotra', 'dev@example.com', 'Hyderabad', '2025-06-01');

WHAT IT DOES:
Adds six customers. Zoya and Dev will have no orders in the sample data.

WHY IT IS NECESSARY:
Customers without orders help demonstrate why LEFT JOIN is useful.

------------------------------
3M. INSERT ORDERS
------------------------------

INSERT INTO orders
(order_id, customer_id, order_date, order_status)
VALUES
(1001, 1, '2025-11-01', 'Completed'),
(1002, 2, '2025-11-02', 'Pending'),
(1003, 1, '2025-11-05', 'Completed'),
(1004, 3, '2025-11-07', 'Cancelled'),
(1005, 4, '2025-11-10', 'Completed');

WHAT IT DOES:
Adds five orders. Asha has two orders. Zoya and Dev have no orders.

WHY IT IS NECESSARY:
The data demonstrates a one-to-many relationship between customers and orders.

------------------------------
3N. INSERT PRODUCTS
------------------------------

INSERT INTO products
(product_id, product_name, category, unit_price)
VALUES
(201, 'Laptop', 'Electronics', 65000),
(202, 'Mouse', 'Electronics', 700),
(203, 'Office Chair', 'Furniture', 4500),
(204, 'Rice Bag', 'Grocery', 900),
(205, 'Keyboard', 'Electronics', 1500),
(206, 'Webcam', 'Electronics', 2200);

WHAT IT DOES:
Adds six products. The Webcam has not been sold in any sample order.

WHY IT IS NECESSARY:
A product without an order helps demonstrate LEFT JOIN from products to
order_items.

------------------------------
3O. INSERT ORDER ITEMS
------------------------------

INSERT INTO order_items
(order_item_id, order_id, product_id, quantity, sale_price)
VALUES
(1, 1001, 201, 1, 65000),
(2, 1001, 202, 2, 700),
(3, 1002, 203, 1, 4500),
(4, 1003, 202, 1, 700),
(5, 1003, 204, 3, 900),
(6, 1005, 201, 1, 65000),
(7, 1005, 205, 1, 1500);

WHAT IT DOES:
Adds the line items that connect individual orders with products.

WHY IT IS NECESSARY:
An order can contain more than one product. order_items stores one row per
product line in an order.

------------------------------
3P. INSERT PAYMENTS
------------------------------

INSERT INTO payments
(payment_id, order_id, payment_date, payment_amount, payment_status)
VALUES
(501, 1001, '2025-11-01', 66400, 'Paid'),
(502, 1003, '2025-11-05', 3400, 'Paid'),
(503, 1005, '2025-11-10', 66500, 'Paid');

WHAT IT DOES:
Adds payment records for three orders. Orders 1002 and 1004 have no payment
record in this sample.

WHY IT IS NECESSARY:
The examples can distinguish orders from successful or recorded payments.

------------------------------
3Q. VERIFY THE DATA
------------------------------

SELECT * FROM departments;
SELECT * FROM employees;
SELECT * FROM customers;
SELECT * FROM orders;
SELECT * FROM products;
SELECT * FROM order_items;
SELECT * FROM payments;

WHAT IT DOES:
Displays the records in each table.

WHY IT IS NECESSARY:
Checking the source tables before joining helps confirm that the expected
sample records are present.

======================================================================
4. UNDERSTANDING TABLE RELATIONSHIPS
======================================================================

A JOIN becomes easier when the relationship between tables is understood.

A. ONE-TO-ONE RELATIONSHIP
One row in Table A is connected to at most one row in Table B, and vice versa.
Example: One user account and one user profile, if the design enforces one
profile per account.

B. ONE-TO-MANY RELATIONSHIP
One row in Table A can be connected to many rows in Table B.
Example: One customer can place many orders.
customers.customer_id -> orders.customer_id

C. MANY-TO-MANY RELATIONSHIP
Many rows in Table A can be connected to many rows in Table B.
Example: Many orders can contain many products, and each product can appear
in many orders.

A junction/bridge table is used to represent the relationship:
orders -> order_items <- products

The order_items table stores order_id and product_id. It also stores
relationship-specific information such as quantity and sale_price.

WHY RELATIONSHIPS ARE NECESSARY:
- They represent how business data is connected.
- They reduce unnecessary repetition.
- They support consistent updates.
- They allow several related tables to be queried together.
- Foreign keys can enforce valid references between tables.

======================================================================
5. BASIC JOIN SYNTAX AND TABLE ALIASES
======================================================================

GENERAL JOIN SYNTAX:

SELECT column_list
FROM table_a
JOIN table_b
    ON table_a.common_column = table_b.common_column;

WHAT IT DOES:
SELECT chooses the columns to display.
FROM identifies the first table.
JOIN identifies another table to combine with it.
ON defines how rows from the tables match.

WHY IT IS NECESSARY:
The database needs a matching condition so that it knows which records are
related. Joining two tables without the correct condition can produce
incorrect combinations and a very large result.

A TABLE ALIAS is a shorter name given to a table for one query.

Example without aliases:

SELECT
    customers.customer_name,
    orders.order_id
FROM customers
INNER JOIN orders
    ON customers.customer_id = orders.customer_id;

Same example with aliases:

SELECT
    c.customer_name,
    o.order_id
FROM customers AS c
INNER JOIN orders AS o
    ON c.customer_id = o.customer_id;

WHAT IT DOES:
AS c gives customers the alias c. AS o gives orders the alias o.

WHY IT IS NECESSARY:
Aliases make long queries shorter and easier to read. They are especially
useful when joining several tables or when a table is joined to itself.

The AS keyword is optional for table aliases in MySQL:

SELECT c.customer_name, o.order_id
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

IMPORTANT JOIN RULE:
Use the actual relationship key in the ON condition. Do not join tables just
because two columns happen to contain similar-looking values.

======================================================================
6. INNER JOIN
======================================================================

WHAT IS INNER JOIN?
INNER JOIN returns only the rows for which the join condition matches in
both tables.

In simple language:
Show records that have a matching record in both tables.

WHY IS IT NECESSARY?
INNER JOIN is useful when the result should contain only related records.
For example, a report of orders with the customers who placed them should
include orders that have a valid matching customer.

BASIC SYNTAX:

SELECT columns
FROM table_a
INNER JOIN table_b
    ON table_a.key_column = table_b.key_column;

EXAMPLE 1: DISPLAY EMPLOYEES WITH THEIR DEPARTMENT NAMES

SELECT
    e.employee_id,
    e.employee_name,
    d.department_name
FROM employees AS e
INNER JOIN departments AS d
    ON e.department_id = d.department_id
ORDER BY e.employee_id;

WHAT IT DOES:
Combines employees with departments using department_id.

WHY IT IS NECESSARY:
The employee table stores the department ID, while the departments table
stores the readable department name. The JOIN displays both together.

EXPECTED MATCHES:
Rahul Sharma     | IT
Priya Verma      | HR
Aman Gupta       | Analytics
Neha Singh       | IT
Karan Mehta      | Finance
Simran Kaur      | HR

Vikram Rao is not included because department_id is NULL. Marketing is not
included because no employee belongs to that department.

EXAMPLE 2: DISPLAY CUSTOMER NAMES WITH THEIR ORDERS

SELECT
    c.customer_name,
    o.order_id,
    o.order_date,
    o.order_status
FROM customers AS c
INNER JOIN orders AS o
    ON c.customer_id = o.customer_id
ORDER BY o.order_id;

WHAT IT DOES:
Matches each order with the customer who placed it.

WHY IT IS NECESSARY:
An order row contains customer_id, not the customer's full name. The JOIN
retrieves the name from customers.

EXPECTED RESULT:
Asha Mehta    | 1001 | 2025-11-01 | Completed
Rohan Kapoor  | 1002 | 2025-11-02 | Pending
Asha Mehta    | 1003 | 2025-11-05 | Completed
Meera Iyer    | 1004 | 2025-11-07 | Cancelled
Kabir Khan    | 1005 | 2025-11-10 | Completed

Asha appears twice because she has two orders.

EXAMPLE 3: DISPLAY PRODUCTS THAT HAVE BEEN ORDERED

SELECT
    p.product_id,
    p.product_name,
    oi.order_id,
    oi.quantity
FROM products AS p
INNER JOIN order_items AS oi
    ON p.product_id = oi.product_id
ORDER BY p.product_id;

WHAT IT DOES:
Returns product rows that have at least one matching order-item row.

WHY IT IS NECESSARY:
It identifies products that actually appear in the order details.
The Webcam is not shown because it has not been ordered.

EXAMPLE 4: FIND COMPLETED ORDERS WITH CUSTOMER DETAILS

SELECT
    o.order_id,
    c.customer_name,
    o.order_date,
    o.order_status
FROM orders AS o
INNER JOIN customers AS c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'Completed';

WHAT IT DOES:
First matches orders to customers, then filters the result to Completed
orders.

WHY IT IS NECESSARY:
Business reports often require only records that meet a specific condition.

EXAMPLE 5: DISPLAY EMPLOYEES WHO EARN MORE THAN 60000 WITH THEIR DEPARTMENT

SELECT
    e.employee_name,
    e.salary,
    d.department_name
FROM employees AS e
INNER JOIN departments AS d
    ON e.department_id = d.department_id
WHERE e.salary > 60000;

WHAT IT DOES:
Returns employees with a matching department and salary above 60000.

WHY IT IS NECESSARY:
It combines related information and applies a business filter in one query.

EXAMPLE 6: DISPLAY EMPLOYEES FROM DELHI-LOCATED DEPARTMENTS

SELECT
    e.employee_name,
    d.department_name,
    d.location
FROM employees AS e
INNER JOIN departments AS d
    ON e.department_id = d.department_id
WHERE d.location = 'Delhi';

WHAT IT DOES:
Matches employees with departments and filters departments located in Delhi.

WHY IT IS NECESSARY:
A condition can be applied to a column from either joined table.

======================================================================
7. LEFT JOIN (LEFT OUTER JOIN)
======================================================================

WHAT IS LEFT JOIN?
LEFT JOIN returns every row from the left table and matching rows from the
right table. If no matching right-side row exists, the right-side columns
contain NULL.

LEFT JOIN and LEFT OUTER JOIN mean the same thing.

WHY IS IT NECESSARY?
It is useful when all records from one table must appear, even when they do
not have a related record in the other table.

EXAMPLE 1: DISPLAY ALL CUSTOMERS AND THEIR ORDERS

SELECT
    c.customer_id,
    c.customer_name,
    o.order_id,
    o.order_status
FROM customers AS c
LEFT JOIN orders AS o
    ON c.customer_id = o.customer_id
ORDER BY c.customer_id, o.order_id;

WHAT IT DOES:
Keeps every customer. Matching order details are displayed when available.
Customers without orders appear with NULL in the order columns.

WHY IT IS NECESSARY:
The company may want to see all registered customers, including customers
who have not purchased anything.

EXPECTED RESULT SUMMARY:
Asha Mehta    | 1001 | Completed
Asha Mehta    | 1003 | Completed
Rohan Kapoor  | 1002 | Pending
Meera Iyer    | 1004 | Cancelled
Kabir Khan    | 1005 | Completed
Zoya Ali      | NULL | NULL
Dev Malhotra  | NULL | NULL

EXAMPLE 2: FIND CUSTOMERS WHO HAVE NEVER PLACED AN ORDER

SELECT
    c.customer_id,
    c.customer_name,
    c.city
FROM customers AS c
LEFT JOIN orders AS o
    ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;

WHAT IT DOES:
Keeps all customers through LEFT JOIN, then selects rows for which no order
was found. The missing order_id is NULL.

WHY IT IS NECESSARY:
This is an anti-join pattern. It answers questions such as:
- Which customers have never purchased?
- Which students have not enrolled?
- Which products have never been ordered?

EXPECTED RESULT:
Zoya Ali
Dev Malhotra

EXAMPLE 3: DISPLAY ALL PRODUCTS INCLUDING PRODUCTS NEVER SOLD

SELECT
    p.product_id,
    p.product_name,
    oi.order_id,
    oi.quantity
FROM products AS p
LEFT JOIN order_items AS oi
    ON p.product_id = oi.product_id
ORDER BY p.product_id;

WHAT IT DOES:
Displays every product. Products with no order-item record have NULL in
order_id and quantity.

WHY IT IS NECESSARY:
A business may want to identify products that are available but have never
been purchased.

EXAMPLE 4: FIND PRODUCTS THAT HAVE NEVER BEEN ORDERED

SELECT
    p.product_id,
    p.product_name
FROM products AS p
LEFT JOIN order_items AS oi
    ON p.product_id = oi.product_id
WHERE oi.order_item_id IS NULL;

WHAT IT DOES:
Returns product rows that have no matching row in order_items.

EXPECTED RESULT:
Webcam

EXAMPLE 5: DISPLAY ALL DEPARTMENTS AND THEIR EMPLOYEES

SELECT
    d.department_id,
    d.department_name,
    e.employee_name
FROM departments AS d
LEFT JOIN employees AS e
    ON d.department_id = e.department_id
ORDER BY d.department_id;

WHAT IT DOES:
Displays all departments, including departments without employees.

WHY IT IS NECESSARY:
Marketing appears even though no employee is assigned to it.

EXAMPLE 6: FIND DEPARTMENTS THAT HAVE NO EMPLOYEES

SELECT
    d.department_id,
    d.department_name
FROM departments AS d
LEFT JOIN employees AS e
    ON d.department_id = e.department_id
WHERE e.employee_id IS NULL;

EXPECTED RESULT:
Marketing

EXAMPLE 7: DISPLAY ALL ORDERS AND PAYMENT INFORMATION

SELECT
    o.order_id,
    o.order_status,
    p.payment_amount,
    p.payment_status
FROM orders AS o
LEFT JOIN payments AS p
    ON o.order_id = p.order_id
ORDER BY o.order_id;

WHAT IT DOES:
Displays every order even when no payment row exists.

WHY IT IS NECESSARY:
It helps identify orders for which no payment record is available.

======================================================================
8. RIGHT JOIN (RIGHT OUTER JOIN)
======================================================================

WHAT IS RIGHT JOIN?
RIGHT JOIN returns every row from the right table and matching rows from
the left table. If no matching left-side row exists, the left-side columns
contain NULL.

RIGHT JOIN and RIGHT OUTER JOIN mean the same thing.

WHY IS IT NECESSARY?
It is useful when every row from the right-hand table must be retained,
even if no matching row exists on the left.

EXAMPLE 1: DISPLAY ALL DEPARTMENTS AND MATCHING EMPLOYEES

SELECT
    e.employee_name,
    d.department_name
FROM employees AS e
RIGHT JOIN departments AS d
    ON e.department_id = d.department_id
ORDER BY d.department_id, e.employee_id;

WHAT IT DOES:
Keeps all departments because departments is the right-side table.
Matching employee names are shown where available.

WHY IT IS NECESSARY:
It includes Marketing even though Marketing currently has no employees.

EXAMPLE 2: FIND DEPARTMENTS WITHOUT EMPLOYEES

SELECT
    d.department_id,
    d.department_name
FROM employees AS e
RIGHT JOIN departments AS d
    ON e.department_id = d.department_id
WHERE e.employee_id IS NULL;

EXPECTED RESULT:
Marketing

EXAMPLE 3: DISPLAY EVERY CUSTOMER AND THEIR ORDER COUNT

SELECT
    o.order_id,
    c.customer_name
FROM orders AS o
RIGHT JOIN customers AS c
    ON o.customer_id = c.customer_id
ORDER BY c.customer_id, o.order_id;

WHAT IT DOES:
Keeps all customers because customers is on the right side.
Customers without orders appear with NULL order_id.

WHY IT IS NECESSARY:
It demonstrates how RIGHT JOIN can preserve the right table.

IMPORTANT:
A RIGHT JOIN can usually be rewritten as a LEFT JOIN by swapping the table
order. Many developers prefer LEFT JOIN because the preserved table is easy
to identify when reading from left to right.

The following two queries represent the same relationship:

-- RIGHT JOIN version
SELECT e.employee_name, d.department_name
FROM employees e
RIGHT JOIN departments d
    ON e.department_id = d.department_id;

-- Equivalent LEFT JOIN version
SELECT e.employee_name, d.department_name
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id;

======================================================================
9. FULL OUTER JOIN – MYSQL WORKAROUND
======================================================================

WHAT IS FULL OUTER JOIN?
A FULL OUTER JOIN returns:
- Matching rows from both tables.
- Unmatched rows from the left table.
- Unmatched rows from the right table.

In simple language, it keeps all rows from both sides and combines the rows
where a match exists.

MYSQL SUPPORT:
MySQL 8.x does not provide a direct FULL OUTER JOIN keyword.
A common workaround is to combine a LEFT JOIN and a RIGHT JOIN using UNION.

EXAMPLE: SHOW ALL EMPLOYEES AND ALL DEPARTMENTS

SELECT
    e.employee_id,
    e.employee_name,
    d.department_id,
    d.department_name
FROM employees AS e
LEFT JOIN departments AS d
    ON e.department_id = d.department_id

UNION

SELECT
    e.employee_id,
    e.employee_name,
    d.department_id,
    d.department_name
FROM employees AS e
RIGHT JOIN departments AS d
    ON e.department_id = d.department_id;

WHAT IT DOES:
The first query includes all employees and matching departments.
The second query includes all departments and matching employees.
UNION combines the results and removes duplicate rows.

WHY IT IS NECESSARY:
It is useful when a report must include unmatched records from both tables.

IMPORTANT:
UNION removes duplicate result rows. UNION ALL keeps duplicates. For a
FULL OUTER JOIN emulation, UNION is commonly used to avoid returning matched
rows twice. If duplicate preservation is required for a particular query,
the UNION ALL version needs an explicit condition to avoid duplicating the
matching rows.

ALTERNATIVE USING LEFT JOIN AND UNION ALL:

SELECT
    e.employee_id,
    e.employee_name,
    d.department_id,
    d.department_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id

UNION ALL

SELECT
    e.employee_id,
    e.employee_name,
    d.department_id,
    d.department_name
FROM departments d
LEFT JOIN employees e
    ON e.department_id = d.department_id
WHERE e.employee_id IS NULL;

WHAT IT DOES:
The first part returns all employee rows and any matching department.
The second part returns only departments that did not match an employee.
UNION ALL combines the two without needing duplicate removal.

WHY IT IS NECESSARY:
This is an efficient way to represent full-outer-join behaviour in MySQL
when the two parts are designed to avoid overlap.

======================================================================
10. CROSS JOIN
======================================================================

WHAT IS CROSS JOIN?
CROSS JOIN returns every possible combination of rows from the first table
and rows from the second table. This is called a Cartesian product.

If the first table has 3 rows and the second table has 4 rows, the result has
3 x 4 = 12 rows.

WHY IS IT NECESSARY?
CROSS JOIN is useful when every combination is required, such as creating
all possible product-size combinations, calendar scenarios or test cases.
It should not be used accidentally because the result can become very large.

EXAMPLE 1: COMBINE EVERY DEPARTMENT WITH EVERY JOB TITLE

SELECT
    d.department_name,
    j.job_title
FROM departments AS d
CROSS JOIN (
    SELECT 'Developer' AS job_title
    UNION ALL
    SELECT 'Analyst'
    UNION ALL
    SELECT 'Manager'
) AS j;

WHAT IT DOES:
Pairs every department with each of the three job titles.

WHY IT IS NECESSARY:
It can generate a planning matrix of possible department and job-title
combinations.

EXAMPLE 2: UNDERSTAND THE NUMBER OF COMBINATIONS

SELECT COUNT(*) AS total_combinations
FROM departments
CROSS JOIN products;

WHAT IT DOES:
Counts every department-product combination.

WHY IT IS NECESSARY:
It demonstrates the Cartesian product. With 5 departments and 6 products,
the result contains 30 combinations.

EXAMPLE 3: DISPLAY EVERY CUSTOMER-PRODUCT PAIR

SELECT
    c.customer_name,
    p.product_name
FROM customers AS c
CROSS JOIN products AS p
ORDER BY c.customer_id, p.product_id;

WHAT IT DOES:
Creates every possible customer and product combination.

WHY IT IS NECESSARY:
It can be used for scenario generation, recommendation candidate generation
or planning. It does not mean that a customer actually bought the product.

======================================================================
11. SELF JOIN
======================================================================

WHAT IS SELF JOIN?
A SELF JOIN is a join in which a table is joined with itself.

WHY IS IT NECESSARY?
It is useful when rows in one table are related to other rows in the same
table.

Examples:
- Employees and their managers.
- Employees and their mentors.
- Categories and parent categories.
- Staff members and reporting supervisors.

In our employees table, manager_id refers to employee_id in the same table.

EXAMPLE 1: DISPLAY EMPLOYEE NAMES WITH THEIR MANAGER NAMES

SELECT
    e.employee_name AS employee_name,
    m.employee_name AS manager_name
FROM employees AS e
LEFT JOIN employees AS m
    ON e.manager_id = m.employee_id
ORDER BY e.employee_id;

WHAT IT DOES:
The employees table is used twice:
- e represents the employee.
- m represents the manager.
The manager_id of the employee matches the employee_id of the manager.

WHY IT IS NECESSARY:
The employee and manager are both stored in the same table. A self join
allows the manager's name to be retrieved without creating a separate
manager table.

EXAMPLE 2: DISPLAY ONLY EMPLOYEES WHO HAVE A MANAGER

SELECT
    e.employee_name AS employee_name,
    m.employee_name AS manager_name
FROM employees e
INNER JOIN employees m
    ON e.manager_id = m.employee_id;

WHAT IT DOES:
Returns only employees with a matching manager record.

WHY IT IS NECESSARY:
INNER JOIN removes employees whose manager_id is NULL.

EXAMPLE 3: FIND EMPLOYEES REPORTING TO RAHUL

SELECT
    e.employee_name,
    m.employee_name AS manager_name
FROM employees e
INNER JOIN employees m
    ON e.manager_id = m.employee_id
WHERE m.employee_name = 'Rahul Sharma';

WHAT IT DOES:
Matches each employee with their manager and keeps employees whose manager
is Rahul Sharma.

WHY IT IS NECESSARY:
It answers reporting-structure questions using one table.

EXAMPLE 4: DISPLAY EMPLOYEE, MANAGER AND DEPARTMENT

SELECT
    e.employee_name,
    m.employee_name AS manager_name,
    d.department_name
FROM employees e
LEFT JOIN employees m
    ON e.manager_id = m.employee_id
LEFT JOIN departments d
    ON e.department_id = d.department_id
ORDER BY e.employee_id;

WHAT IT DOES:
Uses employees twice and departments once to display the employee, manager
and department together.

WHY IT IS NECESSARY:
Business reports often need several related details at the same time.

======================================================================
12. JOINING MORE THAN TWO TABLES
======================================================================

A JOIN query can connect more than two tables. Each additional JOIN needs a
relationship condition that connects the next table to the existing result.

This is common in business analytics because a report may need customer,
order, product and payment information together.

RELATIONSHIP FLOW:

customers
    |
    | customer_id
    v
orders
    |
    | order_id
    v
order_items
    |
    | product_id
    v
products

Payments are also related to orders using order_id.

EXAMPLE 1: DISPLAY CUSTOMER, ORDER AND PRODUCT DETAILS

SELECT
    c.customer_name,
    o.order_id,
    o.order_date,
    p.product_name,
    oi.quantity,
    oi.sale_price
FROM customers AS c
INNER JOIN orders AS o
    ON c.customer_id = o.customer_id
INNER JOIN order_items AS oi
    ON o.order_id = oi.order_id
INNER JOIN products AS p
    ON oi.product_id = p.product_id
ORDER BY o.order_id, oi.order_item_id;

WHAT IT DOES:
Connects four tables to display who placed an order and which products were
included in that order.

WHY IT IS NECESSARY:
Customer details, order details and product details are stored separately.
The JOINs combine them into one useful business report.

EXAMPLE 2: CALCULATE LINE TOTAL FOR EVERY ORDER ITEM

SELECT
    o.order_id,
    c.customer_name,
    p.product_name,
    oi.quantity,
    oi.sale_price,
    oi.quantity * oi.sale_price AS line_total
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
INNER JOIN products p
    ON oi.product_id = p.product_id
ORDER BY o.order_id;

WHAT IT DOES:
Calculates quantity multiplied by sale price for each order-item row.

WHY IT IS NECESSARY:
An analyst often needs line-level revenue, not only product or order names.

EXAMPLE 3: FIND TOTAL ORDER VALUE

SELECT
    o.order_id,
    c.customer_name,
    SUM(oi.quantity * oi.sale_price) AS order_total
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY o.order_id, c.customer_id, c.customer_name
ORDER BY o.order_id;

WHAT IT DOES:
Combines order items belonging to the same order and adds their line totals.

WHY IT IS NECESSARY:
An order may contain more than one product. SUM calculates the complete
value of those product lines.

EXAMPLE 4: DISPLAY COMPLETED ORDER DETAILS WITH PAYMENT INFORMATION

SELECT
    c.customer_name,
    o.order_id,
    o.order_status,
    p.payment_amount,
    p.payment_status
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
LEFT JOIN payments p
    ON o.order_id = p.order_id
WHERE o.order_status = 'Completed';

WHAT IT DOES:
Displays completed orders with customer details and includes payment data
when a matching payment record exists.

WHY IT IS NECESSARY:
LEFT JOIN preserves the order even when payment information is missing.

EXAMPLE 5: FIND CUSTOMER-WISE TOTAL PURCHASE VALUE

SELECT
    c.customer_id,
    c.customer_name,
    SUM(oi.quantity * oi.sale_price) AS total_purchase_value
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_purchase_value DESC;

WHAT IT DOES:
Combines customer, order and order-item data, filters completed orders,
and calculates the total value for each customer.

WHY IT IS NECESSARY:
This pattern is used in customer spending reports and customer-value analysis.

EXAMPLE 6: COUNT HOW MANY PRODUCTS EACH CUSTOMER HAS ORDERED

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(DISTINCT oi.product_id) AS distinct_products_ordered
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
LEFT JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.customer_name
ORDER BY c.customer_id;

WHAT IT DOES:
Preserves all customers and counts distinct products associated with their
orders. Customers with no orders receive a count of zero.

WHY IT IS NECESSARY:
It provides a customer-level product variety metric, including customers
who have not purchased anything.

======================================================================
13. ON VERSUS WHERE IN JOIN QUERIES
======================================================================

ON defines how two tables are related. WHERE filters the rows produced by
the query.

For INNER JOIN, moving a simple filter between ON and WHERE often produces
the same result. For OUTER JOIN, especially LEFT JOIN, the position of a
condition can change the result.

EXAMPLE 1: KEEP EVERY CUSTOMER, BUT MATCH ONLY COMPLETED ORDERS

SELECT
    c.customer_name,
    o.order_id,
    o.order_status
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
   AND o.order_status = 'Completed';

WHAT IT DOES:
Keeps every customer. Only Completed orders are matched. Customers without
a completed order still appear, with NULL order columns.

WHY IT IS NECESSARY:
A condition in ON controls which right-side rows are eligible to match while
preserving all rows from the left table.

EXAMPLE 2: KEEP ONLY CUSTOMERS WITH COMPLETED ORDERS

SELECT
    c.customer_name,
    o.order_id,
    o.order_status
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_status = 'Completed';

WHAT IT DOES:
Filters the result to rows where order_status is Completed. Customers with
no matching order have NULL order_status and are removed by the WHERE filter.

WHY IT IS NECESSARY:
This produces a report containing only customers who have completed orders.

IMPORTANT DIFFERENCE:
Example 1 preserves all customers.
Example 2 keeps only rows with a Completed order.

A WHERE condition on the nullable side of a LEFT JOIN can remove unmatched
rows. This is a common reason a LEFT JOIN appears to behave like an INNER
JOIN.

======================================================================
14. HANDLING NULL VALUES IN JOIN RESULTS
======================================================================

NULL in a JOIN result often means that no matching row was found on the
optional side of an OUTER JOIN.

NULL is not equal to zero, an empty string or the word 'NULL'.

EXAMPLE 1: FIND CUSTOMERS WITHOUT ORDERS

SELECT
    c.customer_name,
    o.order_id
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;

WHAT IT DOES:
Finds customers for whom no order row matched.

WHY IT IS NECESSARY:
It identifies records missing a related business transaction.

EXAMPLE 2: REPLACE NULL DISPLAY VALUES USING COALESCE

SELECT
    c.customer_name,
    COALESCE(o.order_status, 'No Order') AS order_status
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
ORDER BY c.customer_id, o.order_id;

WHAT IT DOES:
COALESCE returns the first non-NULL value. If order_status is NULL, the
query displays 'No Order'.

WHY IT IS NECESSARY:
Reports are easier to understand when missing related information is given
a clear display label.

EXAMPLE 3: COUNT ORDERS FOR EVERY CUSTOMER

SELECT
    c.customer_name,
    COUNT(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY c.customer_id;

WHAT IT DOES:
Counts matching order IDs for each customer. COUNT(column) ignores NULL,
so customers without orders receive zero.

WHY IT IS NECESSARY:
It calculates customer order counts without removing customers who have no
orders.

IMPORTANT:
After a LEFT JOIN, COUNT(*) counts the preserved left-side row even when
there is no matching right-side row. COUNT(o.order_id) counts only non-NULL
matching order IDs. Use the count expression that matches the requirement.

======================================================================
15. ONE-TO-ONE, ONE-TO-MANY AND MANY-TO-MANY IN PRACTICE
======================================================================

A. ONE-TO-ONE

Example idea:
users and user_profiles, where each user has at most one profile and each
profile belongs to one user.

A possible structure:

CREATE TABLE users (
    user_id INT PRIMARY KEY,
    username VARCHAR(80) NOT NULL
);

CREATE TABLE user_profiles (
    profile_id INT PRIMARY KEY,
    user_id INT NOT NULL UNIQUE,
    biography VARCHAR(255),
    CONSTRAINT fk_profile_user
        FOREIGN KEY (user_id) REFERENCES users(user_id)
);

The UNIQUE constraint on user_profiles.user_id prevents multiple profile
rows for the same user.

B. ONE-TO-MANY

Example: One customer can have several orders.

customers.customer_id -> orders.customer_id

Query:

SELECT c.customer_name, o.order_id
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

C. MANY-TO-MANY

Example: One order can contain several products, and one product can appear
in several orders.

orders -> order_items <- products

Query:

SELECT
    o.order_id,
    p.product_name,
    oi.quantity
FROM orders o
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
INNER JOIN products p
    ON oi.product_id = p.product_id;

WHY A BRIDGE TABLE IS NECESSARY:
A single order_id column in products cannot represent all orders containing
the same product. A single product_id column in orders cannot represent all
products in one order. The order_items bridge table stores each order-product
combination as a separate row.

======================================================================
16. COMMON JOIN MISTAKES AND PERFORMANCE PRACTICES
======================================================================

MISTAKE 1: FORGETTING THE JOIN CONDITION

Incorrect or dangerous query:

SELECT *
FROM customers
CROSS JOIN orders;

This deliberately creates every customer-order combination. It does not
match orders to their actual customers.

Correct query:

SELECT
    c.customer_name,
    o.order_id
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

WHY IT MATTERS:
A missing or incorrect join condition can produce a Cartesian product or
incorrect totals.

MISTAKE 2: JOINING ON THE WRONG COLUMN

Incorrect idea:
Joining customers.city to orders.order_status because both columns contain
text values is not a valid relationship.

Correct idea:
Join customers.customer_id to orders.customer_id because the order table
stores the customer's identifier.

WHY IT MATTERS:
A join condition must represent a real relationship in the data model.

MISTAKE 3: USING SELECT * IN LARGE JOIN QUERIES

Less efficient for a report:

SELECT *
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

Prefer selecting the required columns:

SELECT
    c.customer_name,
    o.order_id,
    o.order_date
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

WHY IT MATTERS:
Selecting only required columns makes results easier to read and can reduce
unnecessary data transfer.

MISTAKE 4: NOT USING TABLE ALIASES

When multiple tables contain customer_id, order_id or other repeated column
names, qualify the column with its table alias.

Clear form:

SELECT c.customer_name, o.order_id
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

WHY IT MATTERS:
Qualified columns remove ambiguity and improve readability.

MISTAKE 5: FILTERING THE RIGHT TABLE IN WHERE AFTER A LEFT JOIN

This query removes customers without Completed orders:

SELECT c.customer_name, o.order_id
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_status = 'Completed';

To retain all customers and match only Completed orders, use:

SELECT c.customer_name, o.order_id
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
   AND o.order_status = 'Completed';

WHY IT MATTERS:
The location of a condition can change outer-join results.

MISTAKE 6: DUPLICATE ROWS AFTER JOINING ONE-TO-MANY TABLES

A customer with three orders appears three times after joining customers to
orders. This is not necessarily an error. It reflects the relationship.

If the requirement is to count customers, use:

SELECT COUNT(DISTINCT c.customer_id) AS customer_count
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

WHY IT MATTERS:
COUNT(*) counts result rows, not necessarily unique business entities.

MISTAKE 7: INFLATED SUMS WHEN JOINING MULTIPLE ONE-TO-MANY TABLES

Joining order_items and another one-to-many table such as payment_attempts
can multiply rows. A line item may appear once for each matching payment row.
Summing line totals after that multiplication can overstate revenue.

A safer approach is to aggregate each detail table to the required level
before joining the summaries.

Example: calculate order totals first.

SELECT
    oi.order_id,
    SUM(oi.quantity * oi.sale_price) AS order_total
FROM order_items oi
GROUP BY oi.order_id;

The result contains one row per order. It can then be joined to orders or
customers without repeating every item row for each payment row.

MISTAKE 8: ASSUMING JOIN RETURNS ONLY ONE ROW PER LEFT TABLE ROW

If one customer has five orders, a customer-to-orders join returns five
matching rows for that customer.

WHY IT MATTERS:
Always understand the relationship and expected number of matching rows
before calculating totals or counts.

PERFORMANCE PRACTICES:
1. Join columns should have compatible data types.
2. Use primary keys and foreign keys to model relationships.
3. Index columns frequently used in JOIN conditions and filters when
   performance testing shows the indexes are useful.
4. Select only columns needed in the result.
5. Filter data appropriately, while preserving the intended OUTER JOIN
   behaviour.
6. Inspect execution plans with EXPLAIN when a query is slow.
7. Avoid functions or unnecessary conversions on join keys where they make
   index use difficult.
8. Do not add DISTINCT merely to hide duplicate rows. First understand why
   the join produces multiple rows.

EXPLAIN EXAMPLE:

EXPLAIN
SELECT
    c.customer_name,
    o.order_id
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

WHAT IT DOES:
Shows the optimizer's planned approach for executing the query.

WHY IT IS NECESSARY:
EXPLAIN helps investigate how tables are accessed and which indexes may be
used. It is a starting point for query-performance analysis.

======================================================================
17. PRACTICAL BUSINESS QUESTIONS WITH SOLUTIONS
======================================================================

The following questions use the practice database created earlier.
Each question is followed by a query, what it does and why it is useful.

------------------------------
QUESTION 1: DISPLAY EMPLOYEE NAME AND DEPARTMENT NAME
------------------------------

SELECT
    e.employee_name,
    d.department_name
FROM employees e
INNER JOIN departments d
    ON e.department_id = d.department_id;

WHAT IT DOES:
Matches employees with their departments.

WHY IT IS NECESSARY:
It displays employee and department information stored in separate tables.

------------------------------
QUESTION 2: DISPLAY ALL EMPLOYEES, INCLUDING EMPLOYEES WITHOUT A DEPARTMENT
------------------------------

SELECT
    e.employee_name,
    d.department_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id;

WHAT IT DOES:
Preserves every employee and displays department information where found.

WHY IT IS NECESSARY:
It keeps Vikram in the result even though his department_id is NULL.

------------------------------
QUESTION 3: FIND EMPLOYEES WHO ARE NOT ASSIGNED TO A DEPARTMENT
------------------------------

SELECT
    employee_id,
    employee_name
FROM employees
WHERE department_id IS NULL;

WHAT IT DOES:
Finds employees whose department_id is missing.

WHY IT IS NECESSARY:
It identifies incomplete department assignments. This question does not
require a JOIN because the missing value is already stored in employees.

------------------------------
QUESTION 4: FIND DEPARTMENTS THAT DO NOT HAVE EMPLOYEES
------------------------------

SELECT
    d.department_id,
    d.department_name
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
WHERE e.employee_id IS NULL;

WHAT IT DOES:
Finds departments without a matching employee.

WHY IT IS NECESSARY:
It helps identify departments with no staff assigned.

------------------------------
QUESTION 5: DISPLAY EACH CUSTOMER WITH THEIR ORDER COUNT
------------------------------

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_orders DESC;

WHAT IT DOES:
Keeps all customers and counts their matching orders.

WHY IT IS NECESSARY:
It includes customers with zero orders as well as customers who have placed
multiple orders.

------------------------------
QUESTION 6: FIND CUSTOMERS WHO HAVE PLACED AT LEAST ONE ORDER
------------------------------

SELECT DISTINCT
    c.customer_id,
    c.customer_name
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

WHAT IT DOES:
Returns customers who have a matching order. DISTINCT displays each
customer once even if that customer has multiple orders.

WHY IT IS NECESSARY:
It identifies customers who have converted from registration to purchasing.

------------------------------
QUESTION 7: DISPLAY ORDERS WITH CUSTOMER CITY
------------------------------

SELECT
    o.order_id,
    c.customer_name,
    c.city,
    o.order_date
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
ORDER BY o.order_date;

WHAT IT DOES:
Displays the order together with the customer's city.

WHY IT IS NECESSARY:
It supports location-based order reporting.

------------------------------
QUESTION 8: FIND ALL PRODUCTS THAT HAVE NEVER BEEN SOLD
------------------------------

SELECT
    p.product_id,
    p.product_name
FROM products p
LEFT JOIN order_items oi
    ON p.product_id = oi.product_id
WHERE oi.order_item_id IS NULL;

WHAT IT DOES:
Returns products without a matching order-item record.

WHY IT IS NECESSARY:
It helps identify products with no recorded sales.

------------------------------
QUESTION 9: DISPLAY PRODUCT-WISE QUANTITY SOLD
------------------------------

SELECT
    p.product_id,
    p.product_name,
    COALESCE(SUM(oi.quantity), 0) AS total_quantity_sold
FROM products p
LEFT JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_quantity_sold DESC;

WHAT IT DOES:
Adds the quantities for each product. Products with no order items receive
zero through COALESCE.

WHY IT IS NECESSARY:
It gives a product sales-volume report including products with no sales.

------------------------------
QUESTION 10: CALCULATE REVENUE BY PRODUCT
------------------------------

SELECT
    p.product_name,
    SUM(oi.quantity * oi.sale_price) AS product_revenue
FROM products p
INNER JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY product_revenue DESC;

WHAT IT DOES:
Calculates the total line revenue for each product.

WHY IT IS NECESSARY:
It identifies products that contribute the most sales value.

------------------------------
QUESTION 11: DISPLAY EACH ORDER WITH ITS TOTAL VALUE
------------------------------

SELECT
    o.order_id,
    c.customer_name,
    SUM(oi.quantity * oi.sale_price) AS order_total
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY o.order_id, c.customer_id, c.customer_name
ORDER BY order_total DESC;

WHAT IT DOES:
Combines customer and order details with item-level values and calculates
one total per order.

WHY IT IS NECESSARY:
It converts multiple product lines into a useful order-level business value.

------------------------------
QUESTION 12: FIND THE CUSTOMER WHO SPENT THE MOST ON COMPLETED ORDERS
------------------------------

SELECT
    c.customer_id,
    c.customer_name,
    SUM(oi.quantity * oi.sale_price) AS total_spent
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_spent DESC
LIMIT 1;

WHAT IT DOES:
Calculates completed-order spending per customer and returns the highest
spending customer.

WHY IT IS NECESSARY:
It demonstrates multiple JOINs combined with filtering, aggregation and
sorting.

------------------------------
QUESTION 13: DISPLAY ORDERS THAT DO NOT HAVE A PAYMENT RECORD
------------------------------

SELECT
    o.order_id,
    o.order_status
FROM orders o
LEFT JOIN payments p
    ON o.order_id = p.order_id
WHERE p.payment_id IS NULL;

WHAT IT DOES:
Finds orders with no matching payment row.

WHY IT IS NECESSARY:
It helps identify orders for which no payment record has been stored.

------------------------------
QUESTION 14: DISPLAY CUSTOMER, ORDER AND PAYMENT DETAILS
------------------------------

SELECT
    c.customer_name,
    o.order_id,
    o.order_status,
    p.payment_amount,
    p.payment_status
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
LEFT JOIN payments p
    ON o.order_id = p.order_id
ORDER BY o.order_id;

WHAT IT DOES:
Displays every order with its customer and any available payment record.

WHY IT IS NECESSARY:
It combines operational and payment information while preserving orders
that do not have a payment row.

------------------------------
QUESTION 15: DISPLAY EMPLOYEE, MANAGER AND DEPARTMENT
------------------------------

SELECT
    e.employee_name AS employee,
    m.employee_name AS manager,
    d.department_name
FROM employees e
LEFT JOIN employees m
    ON e.manager_id = m.employee_id
LEFT JOIN departments d
    ON e.department_id = d.department_id
ORDER BY e.employee_id;

WHAT IT DOES:
Uses a self join to find managers and another JOIN to find departments.

WHY IT IS NECESSARY:
It produces a practical employee reporting structure.

------------------------------
QUESTION 16: FIND DEPARTMENTS AND THEIR AVERAGE EMPLOYEE SALARY
------------------------------

SELECT
    d.department_name,
    AVG(e.salary) AS average_salary,
    COUNT(e.employee_id) AS employee_count
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
ORDER BY average_salary DESC;

WHAT IT DOES:
Calculates average salary and employee count for every department.

WHY IT IS NECESSARY:
It supports department-level workforce analysis. A department without
employees has a NULL average and a count of zero.

------------------------------
QUESTION 17: FIND CUSTOMERS WHO ORDERED ELECTRONICS PRODUCTS
------------------------------

SELECT DISTINCT
    c.customer_id,
    c.customer_name
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
INNER JOIN products p
    ON oi.product_id = p.product_id
WHERE p.category = 'Electronics';

WHAT IT DOES:
Connects customers, orders, order items and products, then filters the
result to Electronics products. DISTINCT keeps each customer once.

WHY IT IS NECESSARY:
It answers customer-interest and product-category questions.

------------------------------
QUESTION 18: FIND PRODUCTS THAT WERE ORDERED BY ASHA
------------------------------

SELECT DISTINCT
    p.product_name
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
INNER JOIN products p
    ON oi.product_id = p.product_id
WHERE c.customer_name = 'Asha Mehta';

WHAT IT DOES:
Finds products connected to orders placed by Asha.

WHY IT IS NECESSARY:
It demonstrates filtering a multi-table JOIN using a customer attribute.

------------------------------
QUESTION 19: FIND ORDERS CONTAINING MORE THAN ONE PRODUCT LINE
------------------------------

SELECT
    o.order_id,
    COUNT(oi.order_item_id) AS product_line_count
FROM orders o
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY o.order_id
HAVING COUNT(oi.order_item_id) > 1;

WHAT IT DOES:
Counts the order-item rows for each order and returns orders with more than
one product line.

WHY IT IS NECESSARY:
It identifies orders containing multiple product lines.

------------------------------
QUESTION 20: DISPLAY THE HIGHEST-PRICED PRODUCT IN EACH CATEGORY
------------------------------

SELECT
    p.category,
    p.product_name,
    p.unit_price
FROM products p
INNER JOIN (
    SELECT
        category,
        MAX(unit_price) AS max_price
    FROM products
    GROUP BY category
) AS category_max
    ON p.category = category_max.category
   AND p.unit_price = category_max.max_price;

WHAT IT DOES:
The subquery calculates the maximum product price in each category. The
outer query joins products to those category maximums.

WHY IT IS NECESSARY:
It demonstrates a JOIN with a derived table and returns the actual product
name as well as the maximum price.

======================================================================
18. STUDENT PRACTICE QUESTIONS
======================================================================

Write the SQL queries before checking the solutions in the next section.
Use the join_practice_db database.

BASIC JOIN PRACTICE

1. Display employee names with their department names.
2. Display all departments, including departments without employees.
3. Display all customers with their order IDs.
4. Find customers who have never placed an order.
5. Display products with their order IDs and quantities.
6. Find products that have never been sold.
7. Display every employee with their manager's name.
8. Display all orders with customer names and cities.

AGGREGATION WITH JOINS

9. Count employees in each department.
10. Calculate average salary for each department.
11. Calculate total quantity sold for each product.
12. Calculate revenue for each product.
13. Calculate total value of each order.
14. Calculate total completed-order spending for each customer.
15. Count orders for every customer, including customers with zero orders.

MULTI-TABLE AND BUSINESS QUESTIONS

16. Display customer name, order ID and product name.
17. Find customers who ordered Electronics products.
18. Find the product with the highest total revenue.
19. Find orders that have no payment record.
20. Display employee, manager and department in one result.
21. Find departments with no employees.
22. Find customers who have ordered more than one distinct product.
23. Find the number of completed orders for each city.
24. Find total revenue by customer city for completed orders.
25. Display each order with customer name, payment status and order total.

======================================================================
19. STUDENT PRACTICE SOLUTIONS
======================================================================

SOLUTION 1: EMPLOYEE NAMES WITH DEPARTMENT NAMES

SELECT e.employee_name, d.department_name
FROM employees e
INNER JOIN departments d
    ON e.department_id = d.department_id;

SOLUTION 2: ALL DEPARTMENTS INCLUDING EMPTY DEPARTMENTS

SELECT d.department_name, e.employee_name
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id;

SOLUTION 3: ALL CUSTOMERS WITH ORDER IDS

SELECT c.customer_name, o.order_id
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id;

SOLUTION 4: CUSTOMERS WITHOUT ORDERS

SELECT c.customer_name
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;

SOLUTION 5: PRODUCTS WITH ORDER IDS AND QUANTITIES

SELECT p.product_name, oi.order_id, oi.quantity
FROM products p
INNER JOIN order_items oi
    ON p.product_id = oi.product_id;

SOLUTION 6: PRODUCTS NEVER SOLD

SELECT p.product_name
FROM products p
LEFT JOIN order_items oi
    ON p.product_id = oi.product_id
WHERE oi.order_item_id IS NULL;

SOLUTION 7: EMPLOYEES WITH MANAGER NAMES

SELECT
    e.employee_name AS employee,
    m.employee_name AS manager
FROM employees e
LEFT JOIN employees m
    ON e.manager_id = m.employee_id;

SOLUTION 8: ORDERS WITH CUSTOMER NAMES AND CITIES

SELECT
    o.order_id,
    c.customer_name,
    c.city
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id;

SOLUTION 9: EMPLOYEE COUNT IN EACH DEPARTMENT

SELECT
    d.department_name,
    COUNT(e.employee_id) AS employee_count
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name;

SOLUTION 10: AVERAGE SALARY IN EACH DEPARTMENT

SELECT
    d.department_name,
    AVG(e.salary) AS average_salary
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name;

SOLUTION 11: TOTAL QUANTITY SOLD FOR EACH PRODUCT

SELECT
    p.product_name,
    COALESCE(SUM(oi.quantity), 0) AS total_quantity
FROM products p
LEFT JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name;

SOLUTION 12: REVENUE FOR EACH PRODUCT

SELECT
    p.product_name,
    SUM(oi.quantity * oi.sale_price) AS revenue
FROM products p
INNER JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name;

SOLUTION 13: TOTAL VALUE OF EACH ORDER

SELECT
    o.order_id,
    SUM(oi.quantity * oi.sale_price) AS order_total
FROM orders o
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY o.order_id;

SOLUTION 14: COMPLETED-ORDER SPENDING PER CUSTOMER

SELECT
    c.customer_name,
    SUM(oi.quantity * oi.sale_price) AS total_spent
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY c.customer_id, c.customer_name;

SOLUTION 15: ORDER COUNT FOR EVERY CUSTOMER

SELECT
    c.customer_name,
    COUNT(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;

SOLUTION 16: CUSTOMER, ORDER AND PRODUCT

SELECT
    c.customer_name,
    o.order_id,
    p.product_name
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
INNER JOIN products p
    ON oi.product_id = p.product_id;

SOLUTION 17: CUSTOMERS WHO ORDERED ELECTRONICS

SELECT DISTINCT
    c.customer_name
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
INNER JOIN products p
    ON oi.product_id = p.product_id
WHERE p.category = 'Electronics';

SOLUTION 18: PRODUCT WITH THE HIGHEST TOTAL REVENUE

SELECT
    p.product_name,
    SUM(oi.quantity * oi.sale_price) AS total_revenue
FROM products p
INNER JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_revenue DESC
LIMIT 1;

SOLUTION 19: ORDERS WITHOUT PAYMENT RECORDS

SELECT o.order_id, o.order_status
FROM orders o
LEFT JOIN payments p
    ON o.order_id = p.order_id
WHERE p.payment_id IS NULL;

SOLUTION 20: EMPLOYEE, MANAGER AND DEPARTMENT

SELECT
    e.employee_name AS employee,
    m.employee_name AS manager,
    d.department_name
FROM employees e
LEFT JOIN employees m
    ON e.manager_id = m.employee_id
LEFT JOIN departments d
    ON e.department_id = d.department_id;

SOLUTION 21: DEPARTMENTS WITHOUT EMPLOYEES

SELECT d.department_name
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
WHERE e.employee_id IS NULL;

SOLUTION 22: CUSTOMERS WHO ORDERED MORE THAN ONE DISTINCT PRODUCT

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(DISTINCT oi.product_id) AS distinct_product_count
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.customer_name
HAVING COUNT(DISTINCT oi.product_id) > 1;

SOLUTION 23: COMPLETED ORDER COUNT BY CITY

SELECT
    c.city,
    COUNT(o.order_id) AS completed_order_count
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_status = 'Completed'
GROUP BY c.city;

SOLUTION 24: COMPLETED-ORDER REVENUE BY CUSTOMER CITY

SELECT
    c.city,
    SUM(oi.quantity * oi.sale_price) AS total_revenue
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY c.city
ORDER BY total_revenue DESC;

SOLUTION 25: ORDER, CUSTOMER, PAYMENT AND ORDER TOTAL

SELECT
    c.customer_name,
    o.order_id,
    o.order_status,
    p.payment_status,
    order_totals.order_total
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
LEFT JOIN payments p
    ON o.order_id = p.order_id
LEFT JOIN (
    SELECT
        order_id,
        SUM(quantity * sale_price) AS order_total
    FROM order_items
    GROUP BY order_id
) AS order_totals
    ON o.order_id = order_totals.order_id
ORDER BY o.order_id;

WHY THIS QUERY USES A DERIVED TABLE:
The order_items table can contain multiple rows per order. The derived table
first calculates one total per order. The outer query then joins that single
summary row to the order and payment information. This helps prevent order
item totals from being multiplied when additional one-to-many tables are
joined.

======================================================================
20. QUICK REVISION SHEET
======================================================================

INNER JOIN
Returns only matching rows from both tables.

LEFT JOIN
Returns every row from the left table and matching rows from the right.
Unmatched right-side columns become NULL.

RIGHT JOIN
Returns every row from the right table and matching rows from the left.
Unmatched left-side columns become NULL.

FULL OUTER JOIN
Returns matched and unmatched rows from both tables. MySQL 8.x requires a
workaround, commonly LEFT JOIN UNION RIGHT JOIN or LEFT JOIN UNION ALL with
an anti-match filter.

CROSS JOIN
Returns every possible combination of rows from both tables.

SELF JOIN
Joins a table to itself using aliases to represent different roles.

ON
Defines the relationship or matching condition between joined tables.

WHERE
Filters rows in the query result. In an OUTER JOIN, a WHERE condition on the
nullable side can remove unmatched rows.

DISTINCT
Removes duplicate result rows. It should be used when unique output rows are
actually required, not simply to hide an incorrect join.

GROUP BY
Groups result rows so aggregate functions can calculate a result per group.

HAVING
Filters groups after aggregation.

COUNT(*)
Counts result rows, including rows where some columns are NULL.

COUNT(column_name)
Counts non-NULL values in that column.

COUNT(DISTINCT column_name)
Counts unique non-NULL values in that column.

COALESCE(value, replacement)
Returns the first non-NULL argument.

======================================================================
21. FINAL BUSINESS CHALLENGE – E-COMMERCE REPORT
======================================================================

Use the join_practice_db database to produce a business report.

REQUIREMENT 1:
Display every customer and the number of orders they have placed.

REQUIREMENT 2:
Display every product and the total quantity sold. Products with no sales
must also appear with zero quantity.

REQUIREMENT 3:
Find the total revenue generated by each product category.

REQUIREMENT 4:
Find customers who have placed orders but have no payment record for at
least one order.

REQUIREMENT 5:
Display each order with customer name, product names, quantities and line
revenue.

REQUIREMENT 6:
Find the top customer by completed-order revenue.

REQUIREMENT 7:
Display employees with their department and manager names, including
employees without a department or manager.

REQUIREMENT 8:
Find departments that do not have any employees.

REQUIREMENT 9:
Find products that have never been purchased.

REQUIREMENT 10:
Create a report containing customer city, completed order count and
completed-order revenue.

POSSIBLE SOLUTIONS:

REQUIREMENT 1:
SELECT
    c.customer_name,
    COUNT(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;

REQUIREMENT 2:
SELECT
    p.product_name,
    COALESCE(SUM(oi.quantity), 0) AS quantity_sold
FROM products p
LEFT JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name;

REQUIREMENT 3:
SELECT
    p.category,
    SUM(oi.quantity * oi.sale_price) AS category_revenue
FROM products p
INNER JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.category;

REQUIREMENT 4:
SELECT DISTINCT
    c.customer_id,
    c.customer_name
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
LEFT JOIN payments p
    ON o.order_id = p.order_id
WHERE p.payment_id IS NULL;

REQUIREMENT 5:
SELECT
    o.order_id,
    c.customer_name,
    p.product_name,
    oi.quantity,
    oi.sale_price,
    oi.quantity * oi.sale_price AS line_revenue
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
INNER JOIN products p
    ON oi.product_id = p.product_id
ORDER BY o.order_id, oi.order_item_id;

REQUIREMENT 6:
SELECT
    c.customer_name,
    SUM(oi.quantity * oi.sale_price) AS completed_revenue
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY c.customer_id, c.customer_name
ORDER BY completed_revenue DESC
LIMIT 1;

REQUIREMENT 7:
SELECT
    e.employee_name,
    d.department_name,
    m.employee_name AS manager_name
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.department_id
LEFT JOIN employees m
    ON e.manager_id = m.employee_id;

REQUIREMENT 8:
SELECT d.department_name
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
WHERE e.employee_id IS NULL;

REQUIREMENT 9:
SELECT p.product_name
FROM products p
LEFT JOIN order_items oi
    ON p.product_id = oi.product_id
WHERE oi.order_item_id IS NULL;

REQUIREMENT 10:
SELECT
    c.city,
    COUNT(DISTINCT o.order_id) AS completed_order_count,
    SUM(oi.quantity * oi.sale_price) AS completed_revenue
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY c.city
ORDER BY completed_revenue DESC;

======================================================================
ADDITIONAL REFERENCE
======================================================================

MySQL 8.4 Reference Manual – JOIN Clause:
https://dev.mysql.com/doc/refman/8.4/en/join.html

MySQL 8.4 Reference Manual – Foreign Key Constraints:
https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html

MySQL 8.4 Reference Manual – Outer Join Optimization:
https://dev.mysql.com/doc/refman/8.4/en/outer-join-optimization.html

MySQL 8.4 Reference Manual – EXPLAIN:
https://dev.mysql.com/doc/refman/8.4/en/explain.html

======================================================================
END OF SQL JOINS STUDENT PRACTICAL GUIDE
======================================================================

Key idea to remember:
A JOIN combines related information from separate tables. Before writing a
JOIN, identify the tables, understand the relationship, choose the correct
join type, and write the correct matching condition.

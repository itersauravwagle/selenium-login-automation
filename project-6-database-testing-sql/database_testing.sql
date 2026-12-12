
-- Project 6: Database Testing with SQL

-- 1. Create and select database
CREATE DATABASE IF NOT EXISTS qa_testing_db;
USE qa_testing_db;

-- 2. Create customers table
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    city VARCHAR(50)
);

-- 3. Insert sample customer records
INSERT INTO customers
(customer_id, first_name, last_name, email, city)
VALUES
(1, 'John', 'Smith', 'john@gmail.com', 'Kathmandu'),
(2, 'David', 'Brown', 'david@gmail.com', 'Pokhara'),
(3, 'Sarah', 'Wilson', 'sarah@gmail.com', 'Lalitpur'),
(4, 'Emily', 'Davis', 'emily@gmail.com', 'Biratnagar'),
(5, 'Michael', 'Taylor', 'michael@gmail.com', 'Chitwan');

-- 4. Retrieve all customers
SELECT * FROM customers;

-- 5. Search customers by city
SELECT * FROM customers
WHERE city = 'Kathmandu';

-- 6. Search for a non-existing customer
SELECT * FROM customers
WHERE customer_id = 999;

-- 7. Duplicate primary key test
-- Expected: Error Code 1062
-- Run separately; do not run again on the existing database.
-- INSERT INTO customers
-- (customer_id, first_name, last_name, email, city)
-- VALUES (1, 'Alex', 'Miller', 'alex@gmail.com', 'Kathmandu');

-- 8. Update customer information
UPDATE customers
SET city = 'Bhaktapur'
WHERE customer_id = 1;

-- 9. Verify updated information
SELECT * FROM customers
WHERE customer_id = 1;

-- 10. Delete customer record
DELETE FROM customers
WHERE customer_id = 5;

-- 11. Verify remaining records
SELECT * FROM customers;

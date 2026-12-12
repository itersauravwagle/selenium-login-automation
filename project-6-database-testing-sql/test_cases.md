\# Project 6 – Database Testing with SQL



\## Test Cases



| Test Case ID | Test Scenario | Expected Result | Status |

|---|---|---|---|

| TC01 | Verify database creation | Database `qa\_testing\_db` is created successfully | PASS |

| TC02 | Verify customers table creation | Table `customers` is created successfully | PASS |

| TC03 | Insert five customer records | Five records are inserted successfully | PASS |

| TC04 | Retrieve all customer records | All five records are displayed | PASS |

| TC05 | Search customers by city | Only matching customers are displayed | PASS |

| TC06 | Search for invalid customer ID | No matching records are returned | PASS |

| TC07 | Insert duplicate primary key | MySQL rejects the duplicate entry | PASS |

| TC08 | Update customer information | Customer's city is updated successfully | PASS |

| TC09 | Delete a customer record | Selected customer is deleted successfully | PASS |

| TC10 | Verify remaining customer records | Four customer records remain | PASS |



\## Tools Used



\- MySQL

\- MySQL Workbench

\- SQL



\## SQL Operations Practiced



\- CREATE DATABASE

\- CREATE TABLE

\- INSERT INTO

\- SELECT

\- WHERE

\- UPDATE

\- DELETE

\- Primary Key Validation



\## Project Summary



This project demonstrates basic database testing using MySQL. It covers database and table creation, data insertion, data retrieval, filtering, duplicate primary key validation, updating records, and deleting records.


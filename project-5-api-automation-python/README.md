# Project 5 – API Automation Testing with Python

## Project Overview
This project focuses on API automation testing using Python, Requests, and Pytest.

The goal is to validate different HTTP methods and verify API responses through automated test cases.

## Tools & Technologies
- Python
- Pytest
- Requests Library
- JSONPlaceholder API
- PyCharm

## API Test Scenarios

| Test Case | HTTP Method | Description |
|---|---|---|
| TC01 | GET | Retrieve a single post |
| TC02 | GET | Retrieve all posts |
| TC03 | POST | Create a new post |
| TC04 | PUT | Update an existing post |
| TC05 | PATCH | Partially update a post |
| TC06 | DELETE | Delete an existing post |

## Project Structure

```text
project-5-api-automation-python/
│
├── test_api.py
├── test_cases.md
├── README.md
├── requirements.txt
├── .gitignore
└── .gitattributes
```

## How to Run the Tests

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Execute the tests:

```bash
python -m pytest test_api.py -v
```

## Test Execution Results

All six API automation test cases passed successfully.

## Conclusion

This project demonstrates basic API automation testing using Python and Pytest, covering GET, POST, PUT, PATCH, and DELETE requests.
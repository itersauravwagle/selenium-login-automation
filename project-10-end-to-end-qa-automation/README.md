# Project 10 - End-to-End QA Automation

## Project Overview
This project combines Selenium browser automation and API testing into one QA automation framework using Python and Pytest.

## Technologies Used
- Python
- Selenium WebDriver
- Pytest
- Requests
- JSON
- pytest-html
- Page Object Model (POM)

## Project Structure

```text
project-10-end-to-end-qa-automation/
├── pages/
│   └── login_page.py
├── tests/
│   ├── test_login.py
│   └── test_api.py
├── test_data/
│   └── users.json
├── screenshots/
├── reports/
│   └── report.html
├── conftest.py
├── pytest.ini
├── requirements.txt
├── test_cases.md
├── test_execution_report.md
├── README.md
└── .gitignore
```

## Features
- Automated SauceDemo login testing
- Multiple valid login scenarios
- Invalid and empty login testing
- Page Object Model implementation
- External JSON test data
- Reusable Selenium browser fixture
- API GET and POST testing
- Automatic screenshots on Selenium test failures
- HTML test reporting

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run Tests

Run all tests:

```bash
python -m pytest
```

Generate an HTML report:

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

## Test Results

- Selenium tests: 5 passed
- API tests: 3 passed
- Total: 8 passed
- Failed: 0

## Practice Applications

- Website: https://www.saucedemo.com/
- API: https://jsonplaceholder.typicode.com/

**Note:** JSONPlaceholder is a simulated practice API. POST requests do not permanently modify stored data.

## Conclusion

This project demonstrates an integrated QA automation workflow combining UI testing, API testing, test data management, reusable fixtures, failure screenshots, and HTML reporting.

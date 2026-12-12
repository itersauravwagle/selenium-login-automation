# Project 5 – API Automation Testing

## Test Case Documentation

| Test Case ID | API Method | Test Scenario | Expected Result |
|---|---|---|---|
| TC01 | GET | Retrieve a single post | Status 200 and valid post data |
| TC02 | GET | Retrieve all posts | Status 200 and response contains a list |
| TC03 | POST | Create a new post | Status 201 and new post data returned |
| TC04 | PUT | Update an existing post | Status 200 and updated data returned |
| TC05 | PATCH | Partially update an existing post | Status 200 and updated field returned |
| TC06 | DELETE | Delete an existing post | Status 200 and successful response |

## Test Execution Summary

- Total Test Cases: 6
- Passed: 6
- Failed: 0
- Testing Framework: Pytest
- Programming Language: Python
- API: JSONPlaceholder

## Conclusion

All six API automation test cases were executed successfully using Python and Pytest.
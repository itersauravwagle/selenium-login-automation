# Test Cases - Project 8

## Module 1: Login Testing

### TC-01: Valid Login
- Username: standard_user
- Password: secret_sauce
- Expected Result: User successfully logs in.
- Actual Result: User redirected to the Products page.
- Status: PASS

### TC-02: Invalid Password
- Username: standard_user
- Password: wrong_password
- Expected Result: Error message displayed.
- Actual Result: Invalid username and password error displayed.
- Status: PASS

### TC-03: Empty Login Fields
- Username: Empty
- Password: Empty
- Expected Result: Username required error displayed.
- Actual Result: Username required error displayed.
- Status: PASS

### TC-04: Invalid Username
- Username: wrong_user
- Password: secret_sauce
- Expected Result: Error message displayed.
- Actual Result: Invalid username and password error displayed.
- Status: PASS

## Module 2: Dropdown Testing

### TC-05: Select Dropdown Option
- Action: Select Option 1.
- Expected Result: Option 1 is selected.
- Actual Result: Option 1 successfully selected.
- Status: PASS

## Module 3: JavaScript Alert Testing

### TC-06: Handle JavaScript Alerts
- Action: Accept JS Alert, dismiss JS Confirm, and enter text in JS Prompt.
- Expected Result: All three alerts handled correctly.
- Actual Result: All three alert interactions passed.
- Status: PASS

## Execution Summary
- Total test functions: 6
- Passed: 6
- Failed: 0
# Test Cases - Project 9: Advanced API Automation

## Module 1: GET Request Testing

### TC-01: Retrieve All Users
- Method: GET
- Endpoint: `/users`
- Expected Result: Status code 200 and user data returned.
- Actual Result: User data returned successfully.
- Status: PASS

### TC-02: Retrieve Invalid User
- Method: GET
- Endpoint: `/users/9999`
- Expected Result: Status code 404.
- Actual Result: Status code 404 returned.
- Status: PASS

## Module 2: POST Request Testing

### TC-03: Create New User
- Method: POST
- Endpoint: `/users`
- Expected Result: Status code 201 and created user details returned.
- Actual Result: User details returned successfully.
- Status: PASS

## Module 3: PUT Request Testing

### TC-04: Update Existing User
- Method: PUT
- Endpoint: `/users/1`
- Expected Result: Status code 200 and updated user details returned.
- Actual Result: Updated user details returned.
- Status: PASS

## Module 4: PATCH Request Testing

### TC-05: Partially Update User
- Method: PATCH
- Endpoint: `/users/1`
- Expected Result: Status code 200 and updated name returned.
- Actual Result: Updated name returned.
- Status: PASS

## Module 5: DELETE Request Testing

### TC-06: Delete Existing User
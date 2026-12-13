\# Manual Testing Test Cases



\*\*Project:\*\* Manual Testing \& Bug Tracking with Jira  

\*\*Application:\*\* SauceDemo  

\*\*Module:\*\* Login and Logout



\## TC-01: Verify Login with Valid Credentials



\- \*\*Precondition:\*\* User account exists.

\- \*\*Steps:\*\*

&#x20; 1. Open the login page.

&#x20; 2. Enter username: `standard\_user`.

&#x20; 3. Enter password: `secret\_sauce`.

&#x20; 4. Click Login.

\- \*\*Expected Result:\*\* User successfully logs in.

\- \*\*Actual Result:\*\* User reached the Products page.

\- \*\*Status:\*\* PASS



\## TC-02: Verify Login with Invalid Password



\- \*\*Steps:\*\*

&#x20; 1. Enter username: `standard\_user`.

&#x20; 2. Enter password: `wrong\_password`.

&#x20; 3. Click Login.

\- \*\*Expected Result:\*\* Login is rejected with an error message.

\- \*\*Actual Result:\*\* Application displayed an invalid username/password error.

\- \*\*Status:\*\* PASS



\## TC-03: Verify Login with Invalid Username



\- \*\*Steps:\*\*

&#x20; 1. Enter username: `wrong\_user`.

&#x20; 2. Enter password: `secret\_sauce`.

&#x20; 3. Click Login.

\- \*\*Expected Result:\*\* Login is rejected with an error message.

\- \*\*Actual Result:\*\* Application displayed an invalid username/password error.

\- \*\*Status:\*\* PASS



\## TC-04: Verify Login with Empty Fields



\- \*\*Steps:\*\*

&#x20; 1. Leave username empty.

&#x20; 2. Leave password empty.

&#x20; 3. Click Login.

\- \*\*Expected Result:\*\* Application displays validation messages.

\- \*\*Actual Result:\*\* Application displayed `Epic sadface: Username is required`.

\- \*\*Status:\*\* PASS



\## TC-05: Verify Successful Logout



\- \*\*Precondition:\*\* User is logged in.

\- \*\*Steps:\*\*

&#x20; 1. Open the menu.

&#x20; 2. Click Logout.

\- \*\*Expected Result:\*\* User is redirected to the login page.

\- \*\*Actual Result:\*\* User successfully returned to the login page.

\- \*\*Status:\*\* PASS


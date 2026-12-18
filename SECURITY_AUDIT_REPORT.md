Secure Coding Review – Internship Task 3

1. Project Overview

Project Name: Demo Login System
Programming Language: Python
Security Tool: Bandit
Application Type: Login Authentication Demo

2. Initial Security Review

The initial code review identified a hardcoded password vulnerability.

Finding:

- Issue: Hardcoded Password
- Bandit ID: B105
- Severity: Low
- Confidence: Medium

3. Remediation

The login system was improved by revising its password-handling logic and removing the hardcoded credential from the improved implementation.

4. Final Security Scan

Tool: Bandit

Command:
"py -m bandit secure_login.py"

Results:

- Total lines scanned: 29
- High severity issues: 0
- Medium severity issues: 0
- Low severity issues: 0
- Total issues identified: 0

5. Recommendations

1. Never store passwords in plain text.
2. Use a secure password hashing algorithm such as Argon2id or bcrypt.
3. Validate user inputs.
4. Avoid exposing sensitive authentication information.
5. Use secure error handling.
6. Perform regular security testing.

6. Conclusion

The initial code review identified a hardcoded password issue. After modifying the login implementation, the improved code was scanned again using Bandit.

The final scan reported no issues.

Static analysis should be combined with manual code review and functional security testing for better assurance.
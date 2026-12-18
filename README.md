Secure Coding Review – CodeAlpha Internship Task 3

Project Overview

This project demonstrates a secure coding review of a Python-based login authentication system.

Technologies Used

- Python 3
- Visual Studio Code
- Bandit Static Security Analyzer

Project Files

- "login.py" – Initial login implementation.
- "secure_login.py" – Improved login implementation.
- "SECURITY_AUDIT_REPORT.md" – Security findings and recommendations.

Identified Vulnerability

The initial code contained a hardcoded password (Bandit B105).

Security Improvements

The improved implementation revises password handling to address the identified issue.

Security Testing

Run the following command:

py -m bandit secure_login.py

Final scan result:

- Total lines scanned: 29
- High severity issues: 0
- Medium severity issues: 0
- Low severity issues: 0
- No issues identified by Bandit's enabled checks.

Recommendations

- Use secure password hashing.
- Avoid hardcoded credentials.
- Validate user inputs.
- Perform regular security reviews.

Conclusion

This project demonstrates the importance of secure coding practices, static code analysis, vulnerability identification, and remediation.
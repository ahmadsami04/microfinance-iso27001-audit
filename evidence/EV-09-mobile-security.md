# EV-09 - Sample Mobile Security Assessment

## Evidence Details

| Attribute             | Details                       |
| --------------------- | ----------------------------- |
| Evidence ID           | EV-09                         |
| Annex A Control       | A.8.1 - User endpoint devices |
| Related Risks         | R-08                          |
| Evidence Owner        | Mobile Application Developer  |
| Process               | Mobile application security   |
| Implementation Status | Partial                       |
| System ID             | SYS-02                        |
| Classification        | Fictional sample              |

## 1. Sample Mobile Security Configuration

| Security Measure                    | Simulated Status |
| ----------------------------------- | ---------------- |
| HTTPS communication                 | Enabled          |
| User authentication                 | Enabled          |
| Session expiration                  | Configured       |
| Secure local storage                | Incomplete       |
| Sensitive data caching restrictions | Incomplete       |
| Session data removal after logout   | Not verified     |

## 2. Simulated Storage Assessment

| Test ID | Verification Activity                  | Simulated Result |
| ------- | -------------------------------------- | ---------------- |
| MS-01   | Verify encrypted network communication | Pass             |
| MS-02   | Check local storage protection         | Partial          |
| MS-03   | Check sensitive information caching    | Fail             |
| MS-04   | Verify session cleanup after logout    | Not Tested       |

## 3. Implementation Gap

Basic mobile application security is assumed
to exist, but local storage protection remains
incomplete.

## 4. Recommended Corrective Actions

- Use Android Keystore-backed protection where appropriate.
- Avoid unnecessary storage of sensitive borrower data.
- Remove sensitive session information after logout.
- Review mobile application storage permissions.

## 5. Verification Procedure

- Review mobile application security configuration.
- Inspect local storage for sensitive information.
- Test session expiration and logout behavior.
- Verify protection of locally stored credentials.

## 6. Evidence Limitation

Configuration settings and test results are simulated.
No actual Android application or borrower device
has been examined.

# EV-15 - Sample Logging Assessment

## Evidence Details

| Attribute             | Details                          |
| --------------------- | -------------------------------- |
| Evidence ID           | EV-15                            |
| Annex A Control       | A.8.15 - Logging                 |
| Related Risks         | R-04, R-05, R-06                 |
| Evidence Owner        | IT Security Manager              |
| Process               | Security and transaction logging |
| Implementation Status | Partial                          |
| Classification        | Fictional sample                 |

## 1. Sample Logging Configuration

| Event Category                       | Simulated Status |
| ------------------------------------ | ---------------- |
| Successful user authentication       | Enabled          |
| Failed authentication attempts       | Enabled          |
| Loan record modifications            | Partial          |
| Repayment transactions               | Partial          |
| Administrative configuration changes | Partial          |
| Log integrity protection             | Incomplete       |

## 2. Sample Sanitized Audit Logs

| Timestamp (UTC)     | Account ID | Event                | Result  |
| ------------------- | ---------- | -------------------- | ------- |
| 2026-12-01 08:00:15 | USR-002    | User authentication  | Success |
| 2026-12-01 08:05:22 | USR-001    | User authentication  | Failed  |
| 2026-12-01 08:15:30 | USR-002    | Loan record update   | Success |
| 2026-12-01 08:25:42 | USR-003    | Repayment recorded   | Success |
| 2026-12-01 08:40:10 | USR-004    | Configuration change | Success |

All timestamps, account identifiers and events
are synthetic examples.

## 3. Simulated Logging Test Results

| Test ID | Verification Activity                         | Simulated Result |
| ------- | --------------------------------------------- | ---------------- |
| LG-01   | Record successful authentication              | Pass             |
| LG-02   | Record failed authentication                  | Pass             |
| LG-03   | Verify complete financial transaction logging | Partial          |
| LG-04   | Verify administrative action logging          | Partial          |
| LG-05   | Prevent unauthorized modification of logs     | Fail             |
| LG-06   | Verify approved log retention requirements    | Not Tested       |

## 4. Implementation Gap

Basic application and authentication logs are
assumed to exist, but financial transaction
coverage, administrative logging and log
integrity protection remain incomplete.

## 5. Recommended Corrective Actions

- Record all significant financial transactions.
- Record administrative actions with unique user IDs.
- Protect audit logs against unauthorized modification.
- Synchronize system clocks.
- Establish approved log retention requirements.
- Prevent passwords and sensitive borrower information
  from appearing in application logs.

## 6. Verification Procedure

- Review application and security logging configuration.
- Inspect sanitized authentication and transaction logs.
- Confirm that administrative actions are attributable
  to individual accounts.
- Test protection against unauthorized log modification.
- Review log retention and access permissions.
- Document logging gaps and corrective actions.

## 7. Evidence Limitation

All log entries, configuration settings and test
results are fictional examples.

No production logs or actual financial transactions
have been examined. This artifact does not establish
verified control effectiveness.

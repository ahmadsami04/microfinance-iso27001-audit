# EV-10 - Sample Privileged Access Review

## Evidence Details

| Attribute             | Details                          |
| --------------------- | -------------------------------- |
| Evidence ID           | EV-10                            |
| Annex A Control       | A.8.2 - Privileged access rights |
| Related Risks         | R-04, R-11, R-12                 |
| Evidence Owner        | IT Security Manager              |
| Process               | Privileged access management     |
| Implementation Status | Partial                          |
| Classification        | Fictional sample                 |

## 1. Sample Privileged Account Inventory

| Account ID | Role                      | Authorized System      | Review Status |
| ---------- | ------------------------- | ---------------------- | ------------- |
| USR-004    | System Administrator      | SYS-01, SYS-03, SYS-04 | Pending       |
| ADM-002    | Database Administrator    | SYS-05                 | Pending       |
| ADM-003    | Application Administrator | SYS-04                 | Completed     |

## 2. Sample Authorization Test Results

| Test ID | Verification Activity                                | Simulated Result |
| ------- | ---------------------------------------------------- | ---------------- |
| PA-01   | Restrict administrative access to approved roles     | Pass             |
| PA-02   | Prevent borrower access to administrative functions  | Pass             |
| PA-03   | Verify privileged account reviews                    | Fail             |
| PA-04   | Verify authorization across privileged API endpoints | Partial          |

## 3. Implementation Gap

Administrative roles are assumed to exist, but
privileged access reviews and authorization
coverage remain incomplete.

## 4. Recommended Corrective Actions

- Review all privileged accounts periodically.
- Remove excessive administrative permissions.
- Require approval for privileged access changes.
- Verify authorization at administrative API endpoints.

## 5. Verification Procedure

- Review the privileged account inventory.
- Compare permissions with approved responsibilities.
- Test unauthorized administrative access.
- Review privileged access approval and review records.

## 6. Evidence Limitation

All account identifiers and authorization test
results are fictional. No actual privileged
accounts or production systems have been tested.

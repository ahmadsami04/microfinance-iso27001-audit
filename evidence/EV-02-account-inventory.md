# EV-02 - Sample User Account Inventory

## Evidence Details

| Attribute             | Details                                      |
| --------------------- | -------------------------------------------- |
| Evidence ID           | EV-02                                        |
| Annex A Control       | A.5.16 - Identity management                 |
| Related Risks         | R-01, R-11                                   |
| Evidence Owner        | Identity and Access Management Administrator |
| Process               | Account lifecycle management                 |
| Implementation Status | Partial                                      |
| Evidence Type         | Simulated account inventory                  |
| Classification        | Fictional sample                             |

## 1. Sample Account Inventory

| Account ID | Role                 | Status   | Approval Reference | Lifecycle Review |
| ---------- | -------------------- | -------- | ------------------ | ---------------- |
| USR-001    | Borrower             | Active   | REG-001            | Pending          |
| USR-002    | Loan Officer         | Active   | APR-002            | Completed        |
| USR-003    | Finance Officer      | Active   | APR-003            | Completed        |
| USR-004    | System Administrator | Active   | APR-004            | Pending          |
| USR-005    | Former Employee      | Disabled | REV-005            | Completed        |

## 2. Sample Account Lifecycle Records

| Record ID | Account ID | Action               | Responsible Role  |
| --------- | ---------- | -------------------- | ----------------- |
| LC-001    | USR-002    | Account created      | IAM Administrator |
| LC-002    | USR-003    | Permissions approved | Finance Manager   |
| LC-003    | USR-005    | Account disabled     | IAM Administrator |

## 3. Implementation Gap

Account registration and basic lifecycle procedures
are assumed to exist, but periodic identity reviews
remain incomplete.

## 4. Verification Procedure

- Check that every account has a unique identifier.
- Compare active accounts with authorized users.
- Confirm that obsolete accounts are disabled.
- Review account approval and lifecycle records.

## 5. Evidence Limitation

All account identifiers and lifecycle records are
synthetic examples. No real user accounts or personal
information are included.

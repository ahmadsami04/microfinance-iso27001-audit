# EV-11 - Sample Information Access Restriction Assessment

## Evidence Details

| Attribute             | Details                                |
| --------------------- | -------------------------------------- |
| Evidence ID           | EV-11                                  |
| Annex A Control       | A.8.3 - Information access restriction |
| Related Risks         | R-07, R-11, R-12                       |
| Evidence Owner        | Application Security Engineer          |
| Process               | Application authorization management   |
| Implementation Status | Partial                                |
| Classification        | Fictional sample                       |

## 1. Sample Authorization Rules

| Role            | Resource                 | Access Rule                |
| --------------- | ------------------------ | -------------------------- |
| Borrower        | Personal loan records    | Own records only           |
| Loan Officer    | Loan applications        | Assigned applications only |
| Finance Officer | Repayment records        | Authorized records only    |
| Administrator   | Administrative functions | Approved privileges only   |

## 2. Simulated Authorization Test Results

| Test ID | Verification Activity                                | Simulated Result |
| ------- | ---------------------------------------------------- | ---------------- |
| AR-01   | Allow borrower access to own records                 | Pass             |
| AR-02   | Reject access to another borrower's records          | Not Tested       |
| AR-03   | Reject borrower access to administrative functions   | Pass             |
| AR-04   | Verify authorization across privileged API endpoints | Partial          |

## 3. Implementation Gap

Basic role restrictions are assumed to exist.
Comprehensive server-side authorization testing
remains incomplete.

## 4. Recommended Corrective Actions

- Enforce authorization on every protected endpoint.
- Validate resource ownership before granting access.
- Apply least privilege to administrative functions.
- Conduct comprehensive authorization testing.

## 5. Verification Procedure

- Review server-side authorization rules.
- Compare permissions against approved business roles.
- Test access to records belonging to other users.
- Document authorization failures and corrective actions.

## 6. Evidence Limitation

All authorization rules and test results are fictional.
No production application or actual borrower records
have been examined.

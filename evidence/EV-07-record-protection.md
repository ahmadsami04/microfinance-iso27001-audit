# EV-07 - Sample Record Protection Assessment

## Evidence Details

| Attribute             | Details                                        |
| --------------------- | ---------------------------------------------- |
| Evidence ID           | EV-07                                          |
| Annex A Control       | A.5.33 - Protection of records                 |
| Related Risks         | R-04, R-05, R-06                               |
| Evidence Owner        | Database Administrator                         |
| Process               | Financial and administrative record management |
| Implementation Status | Partial                                        |
| Classification        | Fictional sample                               |

## 1. Sample Record Retention Policy

Financial and administrative records must be
protected against unauthorized modification,
disclosure and deletion.

Retention periods must be approved according to
applicable legal and business requirements.

## 2. Sample Record Inventory

| Record Type            | Storage Location | Responsible Owner       |
| ---------------------- | ---------------- | ----------------------- |
| Loan records           | SYS-05 Database  | Loan Operations Manager |
| Repayment records      | SYS-05 Database  | Finance Manager         |
| Administrative records | Backend services | IT Manager              |
| Transaction records    | SYS-05 Database  | Finance Manager         |

## 3. Simulated Integrity Assessment

| Test ID | Verification Activity                     | Simulated Result |
| ------- | ----------------------------------------- | ---------------- |
| RI-01   | Confirm financial records are retained    | Pass             |
| RI-02   | Check unauthorized record modification    | Partial          |
| RI-03   | Verify protection against record deletion | Partial          |
| RI-04   | Verify record integrity checks            | Fail             |

## 4. Implementation Gap

Records are assumed to be retained, but integrity
protection and unauthorized modification prevention
remain incomplete.

## 5. Verification Procedure

- Review approved record retention requirements.
- Inspect record access permissions.
- Test unauthorized modification and deletion.
- Review integrity verification results.
- Document exceptions and corrective actions.

## 6. Evidence Limitation

All records and test outcomes are simulated.
No production database or actual financial records
have been examined.

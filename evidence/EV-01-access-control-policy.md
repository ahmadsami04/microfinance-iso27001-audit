# EV-01 - Sample Access Control Policy

## Evidence Details

| Attribute             | Details                                |
| --------------------- | -------------------------------------- |
| Evidence ID           | EV-01                                  |
| Annex A Control       | A.5.15 - Access control                |
| Related Risks         | R-07, R-11, R-12                       |
| Evidence Owner        | Information Security Manager           |
| Process               | Access control management              |
| Implementation Status | Partial                                |
| Evidence Type         | Simulated policy and permission matrix |
| Classification        | Fictional sample                       |

## 1. Purpose

Restrict access to MicroLend information and systems
according to business requirements and least privilege.

## 2. Sample Policy Requirements

- Access must be approved by the responsible system owner.
- Users must receive only the permissions required for
  their assigned responsibilities.
- Unauthorized access to borrower records is prohibited.
- Administrative access must be restricted.
- Access must be revoked when no longer required.

## 3. Sample Role Permission Matrix

| Role                 | Borrower Records           | Loan Processing        | System Administration |
| -------------------- | -------------------------- | ---------------------- | --------------------- |
| Borrower             | Own records only           | Submit own application | Denied                |
| Loan Officer         | Assigned records           | Review applications    | Denied                |
| Finance Officer      | Required financial records | Process repayments     | Denied                |
| System Administrator | Restricted                 | Denied                 | Authorized            |
| Auditor              | Approved read-only access  | Read-only              | Denied                |

## 4. Implementation Gap

Basic access rules are assumed to exist, but permission
coverage across all systems remains incomplete.

## 5. Verification Procedure

- Review the approved access control policy.
- Compare assigned permissions with business roles.
- Test authorized and unauthorized access.
- Document exceptions and corrective actions.

## 6. Evidence Limitation

This is a fictional sample policy and permission matrix.
It does not demonstrate actual policy approval or
verified enforcement in a production environment.

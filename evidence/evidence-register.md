---
title: Evidence Register
---

# MicroLend Evidence Register

## 1. Overview

This register documents 20 sample evidence artifacts
associated with the ISO/IEC 27001:2022 Annex A controls
selected during the Task 3 control mapping assessment.

All artifacts are fictional assessment materials
or proposed remediation templates.

## 2. Evidence Register

| Evidence ID | Annex A Control | Related Risks                | Implementation Status | Evidence Artifact                                                               |
| ----------- | --------------- | ---------------------------- | --------------------- | ------------------------------------------------------------------------------- |
| EV-01       | A.5.15          | R-07, R-11, R-12             | Partial               | [Access Control Policy](EV-01-access-control-policy.md)                         |
| EV-02       | A.5.16          | R-01, R-11                   | Partial               | [Account Inventory](EV-02-account-inventory.md)                                 |
| EV-03       | A.5.17          | R-01, R-07                   | Implemented           | [Password Policy](EV-03-password-policy.md)                                     |
| EV-04       | A.5.18          | R-04, R-07, R-11, R-12       | Partial               | [Access Rights Review](EV-04-access-rights-review.md)                           |
| EV-05       | A.5.19          | R-02                         | Partial               | [Supplier Security Assessment](EV-05-supplier-security-assessment.md)           |
| EV-06       | A.5.20          | R-02, R-05                   | Not Implemented       | [Supplier Security Agreement](EV-06-supplier-security-agreement.md)             |
| EV-07       | A.5.33          | R-04, R-05, R-06             | Partial               | [Record Protection](EV-07-record-protection.md)                                 |
| EV-08       | A.5.34          | R-07, R-08                   | Partial               | [Privacy Policy](EV-08-privacy-policy.md)                                       |
| EV-09       | A.8.1           | R-08                         | Partial               | [Mobile Security](EV-09-mobile-security.md)                                     |
| EV-10       | A.8.2           | R-04, R-11, R-12             | Partial               | [Privileged Access Review](EV-10-privileged-access-review.md)                   |
| EV-11       | A.8.3           | R-07, R-11, R-12             | Partial               | [Access Restriction](EV-11-access-restriction.md)                               |
| EV-12       | A.8.5           | R-01, R-02, R-11             | Partial               | [Secure Authentication](EV-12-secure-authentication.md)                         |
| EV-13       | A.8.6           | R-09, R-10                   | Not Implemented       | [Capacity Management](EV-13-capacity-management.md)                             |
| EV-14       | A.8.12          | R-07, R-08                   | Not Implemented       | [Data Leakage Prevention](EV-14-data-leakage-prevention.md)                     |
| EV-15       | A.8.15          | R-04, R-05, R-06             | Partial               | [Logging Assessment](EV-15-logging-assessment.md)                               |
| EV-16       | A.8.16          | R-06, R-09, R-10, R-11, R-12 | Not Implemented       | [Monitoring Activities](EV-16-monitoring-activities.md)                         |
| EV-17       | A.8.20          | R-07, R-09, R-10             | Partial               | [Network Security](EV-17-network-security.md)                                   |
| EV-18       | A.8.24          | R-02, R-04, R-07, R-08       | Partial               | [Cryptography Assessment](EV-18-cryptography-assessment.md)                     |
| EV-19       | A.8.26          | R-02, R-03, R-04, R-11, R-12 | Partial               | [Application Security Requirements](EV-19-application-security-requirements.md) |
| EV-20       | A.8.29          | R-03, R-07, R-08, R-11, R-12 | Not Implemented       | [Security Test Report](EV-20-security-test-report.md)                           |

## 3. Evidence Coverage Summary

| Metric                         | Total |
| ------------------------------ | ----- |
| Selected Annex A controls      | 20    |
| Sample evidence artifacts      | 20    |
| Related security risks covered | 12    |
| Implemented controls           | 1     |
| Partially implemented controls | 14    |
| Not implemented controls       | 5     |

## 4. Evidence Ownership

Each individual evidence artifact identifies
its proposed evidence owner, associated business
or technical process and verification procedure.

## 5. Evidence Integrity

SHA-256 hashes will be recorded in a separate
integrity manifest for all 20 evidence artifacts.

The Python verification script will compare current
file hashes against the recorded manifest and report
modified or missing evidence files.

## 6. Assessment Limitations

Implementation statuses are inherited from the
fictional Task 3 control matrix.

Evidence coverage does not establish ISO 27001
compliance or actual control effectiveness.

No real borrower information, production credentials
or confidential organizational records are included.

## 7. Related Documentation

- [Control Matrix](../control-matrix.html)
- [Evidence Collection Framework](README.html)
- [Return to Evidence Pack](../evidence-pack.html)

# EV-20 - Proposed Application Security Test Plan

## Evidence Details

| Attribute             | Details                                                 |
| --------------------- | ------------------------------------------------------- |
| Evidence ID           | EV-20                                                   |
| Annex A Control       | A.8.29 - Security testing in development and acceptance |
| Related Risks         | R-03, R-07, R-08, R-11, R-12                            |
| Evidence Owner        | Security Testing Engineer                               |
| Process               | Application security testing and acceptance             |
| Implementation Status | Not Implemented                                         |
| Classification        | Fictional remediation template                          |
| Approval Status       | Draft - Not Approved                                    |

## 1. Purpose

Establish a proposed security testing process
for MicroLend applications before deployment
and during significant application changes.

## 2. Proposed Testing Scope

| System ID | Component           | Testing Focus                           |
| --------- | ------------------- | --------------------------------------- |
| SYS-01    | Web Server          | Web application security                |
| SYS-02    | Android Application | Mobile data protection                  |
| SYS-03    | API Gateway         | API authorization                       |
| SYS-04    | Backend Services    | Input validation and access control     |
| SYS-05    | Database            | Data protection and access restrictions |

## 3. Proposed Security Test Cases

| Test ID | Verification Activity                     | Related Risk | Result     |
| ------- | ----------------------------------------- | ------------ | ---------- |
| ST-01   | Verify loan application input validation  | R-03         | Not Tested |
| ST-02   | Verify protection of borrower information | R-07         | Not Tested |
| ST-03   | Verify secure mobile data storage         | R-08         | Not Tested |
| ST-04   | Verify prevention of privilege escalation | R-11         | Not Tested |
| ST-05   | Verify privileged API authorization       | R-12         | Not Tested |

## 4. Sample Security Verification Report

| Assessment Metric            | Current Status |
| ---------------------------- | -------------- |
| Planned security test cases  | 5              |
| Executed test cases          | 0              |
| Passed test cases            | 0              |
| Failed test cases            | 0              |
| Pending test cases           | 5              |
| Security acceptance decision | Pending        |

## 5. Proposed Acceptance Criteria

- All mandatory security tests must be completed.
- Critical security findings must be resolved before release.
- High-risk findings must be resolved or formally accepted
  by authorized management.
- Corrected vulnerabilities must be retested.
- Security acceptance must be documented and approved.

## 6. Implementation Gap

Formal security testing during development
and application acceptance is assumed to be absent.

## 7. Recommended Corrective Actions

- Establish an approved security testing plan.
- Prepare a controlled testing environment.
- Perform application and API security assessments.
- Record identified weaknesses and corrective actions.
- Retest corrected findings before release.

## 8. Verification Procedure

- Review the approved security testing plan.
- Examine completed security test reports.
- Verify traceability between tests and identified risks.
- Review remediation and retesting records.
- Confirm documented security acceptance approval.

## 9. Evidence Limitation

This document is a fictional remediation template
and sample verification report structure.

No security tests or vulnerability scans have
actually been performed. This artifact does not
demonstrate implemented security testing or
verified control effectiveness.

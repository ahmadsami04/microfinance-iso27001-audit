# MicroLend - ISO 27001 Annex A Control Implementation Matrix

## 1. Introduction

This document maps the information security risks
identified during Task 2 to relevant ISO/IEC 27001:2022
Annex A controls.

MicroLend is a fictional microfinance lending platform
serving 40,000 borrowers through web and Android
applications.

The objective is to identify appropriate security
controls, explain how they mitigate identified risks,
assess simulated implementation status and define
the evidence required for audit verification.

## 2. Assessment Objectives

- Map relevant Annex A controls to all 12 identified risks.
- Prioritize controls addressing critical and high risks.
- Explain how each selected control mitigates risk.
- Identify control implementation gaps.
- Define evidence requirements for each selected control.
- Establish a foundation for the Task 4 evidence pack.

## 3. Implementation Status Definitions

| Status          | Definition                                                                    |
| --------------- | ----------------------------------------------------------------------------- |
| Implemented     | Assumed to be fully established and operational within the fictional scenario |
| Partial         | Assumed to be established but with incomplete coverage or effectiveness       |
| Not Implemented | Assumed to be absent or not yet operational                                   |

## 4. Assessment Methodology

The control mapping is based on:

- The system inventory developed during Task 1.
- The data flow diagram and defined trust boundaries.
- The 12 STRIDE threats identified during Task 2.
- The existing likelihood and impact risk scores.
- Relevant ISO/IEC 27001:2022 Annex A controls.

Each selected control is assigned a control ID,
associated risk IDs, mitigation explanation,
implementation status and evidence requirements.

## 5. Assessment Assumptions and Limitations

- MicroLend is a fictional organization.
- Implementation statuses represent simulated conditions.
- No actual production controls have been verified.
- Evidence requirements describe artifacts that an
  auditor would need to examine.
- Sample evidence will be developed during Task 4.
- Existing inherent risk scores remain unchanged.
- Residual risk requires separate evaluation after
  control effectiveness has been assessed.
- This matrix is a targeted risk-based assessment,
  not a complete Statement of Applicability or
  formal ISO 27001 certification assessment.

## 6. Control Implementation Matrix

The following matrix contains 20 selected Annex A
controls associated with the risks identified in Task 2.

All implementation statuses and current conditions
are simulated. Evidence IDs identify required audit
artifacts, not evidence that has already been collected.

| Control ID | Control Name                                               | Risk IDs                     | Risk Mitigation                                                                            | Status          | Assumed Current Condition                                                          | Evidence Required                                                        |
| ---------- | ---------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------ | --------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| A.5.15     | Access control                                             | R-07, R-11, R-12             | Restrict access according to business roles and authorization requirements                 | Partial         | Access rules exist but coverage is incomplete                                      | EV-01: Access control policy and role permission matrix                  |
| A.5.16     | Identity management                                        | R-01, R-11                   | Manage unique identities and prevent unauthorized or obsolete accounts                     | Partial         | Account registration exists but lifecycle reviews are incomplete                   | EV-02: User account inventory and account lifecycle records              |
| A.5.17     | Authentication information                                 | R-01, R-07                   | Protect passwords and authentication secrets from unauthorized disclosure                  | Implemented     | Secure password hashing and secret handling are assumed                            | EV-03: Password policy and sanitized authentication configuration        |
| A.5.18     | Access rights                                              | R-04, R-07, R-11, R-12       | Review and revoke excessive or unnecessary permissions                                     | Partial         | Access provisioning exists but periodic reviews are missing                        | EV-04: Access approval records and access review reports                 |
| A.5.19     | Information security in supplier relationships             | R-02                         | Assess security risks associated with the payment processor                                | Partial         | Supplier identified but security assessment is incomplete                          | EV-05: Supplier security assessment and risk questionnaire               |
| A.5.20     | Addressing information security within supplier agreements | R-02, R-05                   | Establish payment authentication, transaction accountability and security responsibilities | Not Implemented | Formal supplier security requirements are assumed absent                           | EV-06: Supplier agreement and security requirements checklist            |
| A.5.33     | Protection of records                                      | R-04, R-05, R-06             | Protect financial and administrative records from unauthorized changes or deletion         | Partial         | Records are retained but integrity protection is incomplete                        | EV-07: Record retention policy and integrity verification results        |
| A.5.34     | Privacy and protection of PII                              | R-07, R-08                   | Limit collection, storage and disclosure of sensitive borrower information                 | Partial         | Information classification exists but privacy procedures are incomplete            | EV-08: Privacy policy and personal information inventory                 |
| A.8.1      | User endpoint devices                                      | R-08                         | Apply secure mobile application storage and session protection                             | Partial         | Basic application security exists but local storage protection is incomplete       | EV-09: Mobile security configuration and storage assessment              |
| A.8.2      | Privileged access rights                                   | R-04, R-11, R-12             | Restrict administrative permissions according to least privilege                           | Partial         | Administrative roles exist but privileged access reviews are incomplete            | EV-10: Privileged account inventory and authorization test results       |
| A.8.3      | Information access restriction                             | R-07, R-11, R-12             | Enforce server-side authorization and restrict access to borrower records                  | Partial         | Basic role restrictions exist but comprehensive authorization testing is missing   | EV-11: Authorization rules and access restriction test results           |
| A.8.5      | Secure authentication                                      | R-01, R-02, R-11             | Strengthen user authentication and authenticate external payment messages                  | Partial         | Password authentication exists but MFA and callback authentication are incomplete  | EV-12: Authentication configuration and authentication test results      |
| A.8.6      | Capacity management                                        | R-09, R-10                   | Monitor resource usage and apply capacity limits to maintain service availability          | Not Implemented | Formal capacity planning and load testing are assumed absent                       | EV-13: Capacity plan, rate-limit configuration and load test report      |
| A.8.12     | Data leakage prevention                                    | R-07, R-08                   | Detect and restrict unauthorized transfer of sensitive information                         | Not Implemented | Dedicated data leakage prevention measures are assumed absent                      | EV-14: Data leakage prevention rules and simulated transfer test results |
| A.8.15     | Logging                                                    | R-04, R-05, R-06             | Record financial transactions and administrative actions to support accountability         | Partial         | Basic logs exist but transaction coverage and log protection are incomplete        | EV-15: Sanitized audit logs and logging configuration                    |
| A.8.16     | Monitoring activities                                      | R-06, R-09, R-10, R-11, R-12 | Detect suspicious administrative actions, abnormal traffic and authorization failures      | Not Implemented | Centralized security monitoring is assumed absent                                  | EV-16: Monitoring rules, sample alerts and incident detection records    |
| A.8.20     | Networks security                                          | R-07, R-09, R-10             | Protect network services and restrict unauthorized or excessive traffic                    | Partial         | Basic network filtering exists but advanced traffic protection is incomplete       | EV-17: Firewall rules and network security test results                  |
| A.8.24     | Use of cryptography                                        | R-02, R-04, R-07, R-08       | Authenticate payment messages and protect sensitive data confidentiality and integrity     | Partial         | HTTPS is assumed enabled but storage encryption and payment signing are incomplete | EV-18: TLS configuration, encryption settings and key management policy  |
| A.8.26     | Application security requirements                          | R-02, R-03, R-04, R-11, R-12 | Define validation, transaction integrity and authorization requirements                    | Partial         | Basic security requirements exist but coverage is incomplete                       | EV-19: Application security requirements and validation test cases       |
| A.8.29     | Security testing in development and acceptance             | R-03, R-07, R-08, R-11, R-12 | Identify input validation, data exposure and authorization weaknesses before release       | Not Implemented | Formal application security testing is assumed absent                              | EV-20: Security test plan and simulated verification report              |

The selected controls address authentication, access
management, supplier security, financial record
integrity, borrower privacy, service availability
and application security.

Controls associated with R-07 and R-11 receive
priority because these risks have the highest
inherent risk scores in the Task 2 risk register.

Evidence collection and verification will be
performed using clearly labelled sample artifacts
during Task 4.

## 7. Risk Coverage Summary

The following table demonstrates traceability between
the 12 identified risks and the selected Annex A controls.

| Risk ID | Risk Description                    | Risk Score | Mapped Annex A Controls                                               |
| ------- | ----------------------------------- | ---------: | --------------------------------------------------------------------- |
| R-01    | Borrower account impersonation      |         16 | A.5.16, A.5.17, A.8.5                                                 |
| R-02    | Payment processor impersonation     |         15 | A.5.19, A.5.20, A.8.5, A.8.24, A.8.26                                 |
| R-03    | Loan application tampering          |         16 | A.8.26, A.8.29                                                        |
| R-04    | Financial record tampering          |         15 | A.5.18, A.5.33, A.8.2, A.8.15, A.8.24, A.8.26                         |
| R-05    | Repayment repudiation               |         12 | A.5.20, A.5.33, A.8.15                                                |
| R-06    | Administrative action repudiation   |          9 | A.5.33, A.8.15, A.8.16                                                |
| R-07    | Borrower data disclosure            |         20 | A.5.15, A.5.17, A.5.18, A.5.34, A.8.3, A.8.12, A.8.20, A.8.24, A.8.29 |
| R-08    | Mobile data exposure                |         12 | A.5.34, A.8.1, A.8.12, A.8.24, A.8.29                                 |
| R-09    | API denial of service               |         16 | A.8.6, A.8.16, A.8.20                                                 |
| R-10    | Web application denial of service   |         16 | A.8.6, A.8.16, A.8.20                                                 |
| R-11    | Administrative privilege escalation |         20 | A.5.15, A.5.16, A.5.18, A.8.2, A.8.3, A.8.5, A.8.16, A.8.26, A.8.29   |
| R-12    | Privileged API access               |         15 | A.5.15, A.5.18, A.8.2, A.8.3, A.8.16, A.8.26, A.8.29                  |

All 12 identified risks have at least one relevant
Annex A control mapped to them.

Risk coverage: 12 out of 12 (100%).

Risk coverage indicates mapping completeness only.
It does not demonstrate effective risk mitigation
or verified security control implementation.

## 8. Implementation Status Summary

### Control Status Distribution

| Implementation Status | Number of Controls | Percentage |
| --------------------- | -----------------: | ---------: |
| Implemented           |                  1 |         5% |
| Partial               |                 14 |        70% |
| Not Implemented       |                  5 |        25% |
| Total                 |                 20 |       100% |

### Control Category Distribution

| Annex A Category     | Number of Selected Controls |
| -------------------- | --------------------------: |
| Organizational (A.5) |                           8 |
| People (A.6)         |                           0 |
| Physical (A.7)       |                           0 |
| Technological (A.8)  |                          12 |
| Total                |                          20 |

### Priority Implementation Gaps

| Control ID | Control Name                                               | Evidence ID |
| ---------- | ---------------------------------------------------------- | ----------- |
| A.5.20     | Addressing information security within supplier agreements | EV-06       |
| A.8.6      | Capacity management                                        | EV-13       |
| A.8.12     | Data leakage prevention                                    | EV-14       |
| A.8.16     | Monitoring activities                                      | EV-16       |
| A.8.29     | Security testing in development and acceptance             | EV-20       |

### Recommended Next Steps

1. Prioritize controls addressing critical risks R-07
   and R-11.
2. Address the five controls assumed to be absent.
3. Improve the coverage of partially implemented controls.
4. Prepare sample evidence artifacts and verification
   scripts during Task 4.
5. Reassess residual risks after evaluating control
   effectiveness.

### Conclusion

This assessment maps 20 selected ISO/IEC 27001:2022
Annex A controls to all 12 identified MicroLend risks.

Each control has a documented mitigation explanation,
simulated implementation status and evidence requirement.

The fictional implementation baseline indicates that
19 of the 20 selected controls require implementation
or improvement.

These figures represent simulated assessment conditions,
not verified audit findings or an ISO 27001 compliance
percentage. The remaining Annex A controls have not
been assessed in this targeted exercise.

### Control Status Distribution

| Implementation Status | Number of Controls | Percentage |
| --------------------- | -----------------: | ---------: |
| Implemented           |                  1 |         5% |
| Partial               |                 14 |        70% |
| Not Implemented       |                  5 |        25% |
| Total                 |                 20 |       100% |

### Control Category Distribution

| Annex A Category     | Number of Selected Controls |
| -------------------- | --------------------------: |
| Organizational (A.5) |                           8 |
| People (A.6)         |                           0 |
| Physical (A.7)       |                           0 |
| Technological (A.8)  |                          12 |
| Total                |                          20 |

### Priority Implementation Gaps

| Control ID | Control Name                                               | Evidence ID |
| ---------- | ---------------------------------------------------------- | ----------- |
| A.5.20     | Addressing information security within supplier agreements | EV-06       |
| A.8.6      | Capacity management                                        | EV-13       |
| A.8.12     | Data leakage prevention                                    | EV-14       |
| A.8.16     | Monitoring activities                                      | EV-16       |
| A.8.29     | Security testing in development and acceptance             | EV-20       |

### Recommended Next Steps

1. Prioritize controls addressing critical risks R-07
   and R-11.
2. Address the five controls assumed to be absent.
3. Improve the coverage of partially implemented controls.
4. Prepare sample evidence artifacts and verification
   scripts during Task 4.
5. Reassess residual risks after evaluating control
   effectiveness.

### Conclusion

This assessment maps 20 selected ISO/IEC 27001:2022
Annex A controls to all 12 identified MicroLend risks.

Each control has a documented mitigation explanation,
simulated implementation status and evidence requirement.

The fictional implementation baseline indicates that
19 of the 20 selected controls require implementation
or improvement.

These figures represent simulated assessment conditions,
not verified audit findings or an ISO 27001 compliance
percentage. The remaining Annex A controls have not
been assessed in this targeted exercise.

## 9. References

- [ISO/IEC 27001:2022](https://www.iso.org/standard/27001)
- [ISACA ISO 27001 Implementation Guide](https://isaca.de/images/Publikationen/Leitfaden/ISACA_Implementation_guide_ISOIEC_27001_2022_Englisch_final.pdf)
- [ISO 27001 Risk Register Example](https://github.com/DIN-DKE/ISO_27001_ISO27001-Risk-Register)
- [ISO 27001 FinTech Risk Assessment Example](https://github.com/Arik-Abdullah/iso27001-risk-assessment)

## 10. Related Project Documentation

- [System Inventory](inventory.md)
- [Audit Scope](scope.md)
- [STRIDE Risk Register](risk-register.md)

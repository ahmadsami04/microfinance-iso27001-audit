# MicroLend - STRIDE Threat Model and Risk Register

## 1. Introduction

This document identifies and ranks information security
threats affecting MicroLend, a fictional microfinance
lending platform serving 40,000 borrowers.

The assessment is based on the system inventory, audit
scope and data flow diagram developed during Task 1.

## 2. Assessment Methodology

The STRIDE framework is used to identify threats across
six security categories.

| Category               | Security Property |
| ---------------------- | ----------------- |
| Spoofing               | Authentication    |
| Tampering              | Integrity         |
| Repudiation            | Non-repudiation   |
| Information Disclosure | Confidentiality   |
| Denial of Service      | Availability      |
| Elevation of Privilege | Authorization     |

## 3. Risk Scoring Methodology

Risk Score = Likelihood x Impact

Both likelihood and impact are rated on a scale of 1 to 5.

### Likelihood Scale

| Score | Rating         | Description                                       |
| ----- | -------------- | ------------------------------------------------- |
| 1     | Rare           | Requires exceptional circumstances                |
| 2     | Unlikely       | Requires significant access or unusual conditions |
| 3     | Possible       | Credible under realistic conditions               |
| 4     | Likely         | Common threat with considerable exposure          |
| 5     | Almost Certain | Expected to occur frequently                      |

### Impact Scale

| Score | Rating     | Description                                             |
| ----- | ---------- | ------------------------------------------------------- |
| 1     | Negligible | Minimal business disruption                             |
| 2     | Minor      | Limited and easily recoverable consequences             |
| 3     | Moderate   | Noticeable financial or operational damage              |
| 4     | Major      | Serious financial loss, data exposure or disruption     |
| 5     | Severe     | Extensive borrower harm or critical business disruption |

### Risk Classification

| Risk Score | Risk Level |
| ---------- | ---------- |
| 1-4        | Low        |
| 5-11       | Medium     |
| 12-19      | High       |
| 20-25      | Critical   |

## 4. Assessment Assumptions

- The platform and its architecture are fictional.
- All rankings are scenario-based estimates.
- The assessment considers inherent risk before crediting
  unverified security controls.
- No actual vulnerabilities or security incidents have
  been confirmed.
- Risk scores will support subsequent ISO 27001 Annex A
  control mapping.

  ## 5. STRIDE Risk Register

| Risk ID | Asset ID | Threat                                                                     | STRIDE Category        | Likelihood | Impact | Risk Score | Risk Level |
| ------- | -------- | -------------------------------------------------------------------------- | ---------------------- | ---------: | -----: | ---------: | ---------- |
| R-01    | SYS-02   | Borrower account impersonation using stolen credentials                    | Spoofing               |          4 |      4 |         16 | High       |
| R-02    | SYS-06   | Forged payment processor callback impersonating the legitimate provider    | Spoofing               |          3 |      5 |         15 | High       |
| R-03    | SYS-04   | Unauthorized modification of loan application details                      | Tampering              |          4 |      4 |         16 | High       |
| R-04    | SYS-05   | Unauthorized modification of loan balances and repayment records           | Tampering              |          3 |      5 |         15 | High       |
| R-05    | SYS-04   | Borrower disputes a repayment due to insufficient transaction records      | Repudiation            |          3 |      4 |         12 | High       |
| R-06    | SYS-01   | Administrator denies performing an unauthorized configuration change       | Repudiation            |          3 |      3 |          9 | Medium     |
| R-07    | SYS-05   | Unauthorized disclosure of sensitive borrower and financial records        | Information Disclosure |          4 |      5 |         20 | Critical   |
| R-08    | SYS-02   | Exposure of sensitive borrower information stored on mobile devices        | Information Disclosure |          3 |      4 |         12 | High       |
| R-09    | SYS-03   | Excessive API requests disrupt lending services                            | Denial of Service      |          4 |      4 |         16 | High       |
| R-10    | SYS-01   | Distributed denial-of-service attack makes the web application unavailable | Denial of Service      |          4 |      4 |         16 | High       |
| R-11    | SYS-04   | Borrower gains unauthorized administrative privileges                      | Elevation of Privilege |          4 |      5 |         20 | Critical   |
| R-12    | SYS-03   | Unauthorized access to privileged API operations                           | Elevation of Privilege |          3 |      5 |         15 | High       |

## 6. Risk Ranking Rationale

### R-01 - Borrower Account Impersonation

- Likelihood (4): Credential theft and password reuse
  are common threats to internet-facing applications.
- Impact (4): Account impersonation could result in
  fraudulent loan applications and unauthorized access
  to borrower information.

### R-02 - Payment Processor Impersonation

- Likelihood (3): Forged payment callbacks are plausible
  where external transaction messages are not adequately
  authenticated.
- Impact (5): False payment confirmations could cause
  significant financial losses and incorrect loan balances.

### R-03 - Loan Application Tampering

- Likelihood (4): Borrower-submitted information creates
  opportunities for manipulation if server-side validation
  is inadequate.
- Impact (4): Modified application details could lead to
  fraudulent loan approvals and financial losses.

### R-04 - Financial Record Tampering

- Likelihood (3): Unauthorized database modification
  generally requires compromised credentials, application
  access or excessive permissions.
- Impact (5): Altered loan balances and repayment records
  could compromise financial integrity across the platform.

### R-05 - Repayment Repudiation

- Likelihood (3): Transaction disputes are credible when
  payment records and audit trails are insufficient.
- Impact (4): Inability to verify repayments could cause
  financial disputes, reconciliation problems and losses.

### R-06 - Administrative Action Repudiation

- Likelihood (3): Administrative changes may be difficult
  to attribute when individual activity logging is inadequate.
- Impact (3): Untraceable changes could delay investigations
  and weaken accountability.

### R-07 - Borrower Data Disclosure

- Likelihood (4): Sensitive databases are attractive targets,
  and compromised applications or credentials could expose
  stored information.
- Impact (5): Exposure of records belonging to potentially
  40,000 borrowers could cause extensive privacy, financial
  and reputational harm.

### R-08 - Mobile Data Exposure

- Likelihood (3): Lost, stolen or compromised mobile devices
  could expose locally stored application information.
- Impact (4): Exposure of sensitive personal or financial
  information could result in identity theft and borrower harm.

### R-09 - API Denial of Service

- Likelihood (4): Public-facing APIs are exposed to excessive
  requests and automated traffic.
- Impact (4): API disruption could affect both web and mobile
  lending services, including repayment processing.

### R-10 - Web Application Denial of Service

- Likelihood (4): Internet-facing web servers are exposed
  to denial-of-service attacks.
- Impact (4): Extended web application downtime could
  prevent borrowers from accessing loans and repayment
  services.

### R-11 - Administrative Privilege Escalation

- Likelihood (4): Multiple application roles create
  opportunities for authorization failures when access
  restrictions are not properly enforced.
- Impact (5): Unauthorized administrative access could
  compromise borrower accounts, financial records and
  critical business operations.

### R-12 - Privileged API Access

- Likelihood (3): Unauthorized access to privileged API
  operations is plausible if authorization checks are
  inadequate.
- Impact (5): Access to sensitive administrative operations
  could enable unauthorized financial transactions and
  widespread compromise of platform information.

  ## 7. Risk Prioritization Summary

### Risk Distribution

| Risk Level | Number of Risks | Percentage |
| ---------- | --------------: | ---------: |
| Critical   |               2 |     16.67% |
| High       |               9 |     75.00% |
| Medium     |               1 |      8.33% |
| Low        |               0 |      0.00% |
| Total      |              12 |    100.00% |

### STRIDE Category Coverage

| STRIDE Category        | Number of Threats |
| ---------------------- | ----------------: |
| Spoofing               |                 2 |
| Tampering              |                 2 |
| Repudiation            |                 2 |
| Information Disclosure |                 2 |
| Denial of Service      |                 2 |
| Elevation of Privilege |                 2 |
| Total                  |                12 |

### Risk Treatment Priorities

| Priority     | Risk IDs                                             | Recommended Action                                     |
| ------------ | ---------------------------------------------------- | ------------------------------------------------------ |
| 1 - Critical | R-07, R-11                                           | Prioritize security control selection and verification |
| 2 - High     | R-01, R-02, R-03, R-04, R-05, R-08, R-09, R-10, R-12 | Plan appropriate risk mitigation measures              |
| 3 - Medium   | R-06                                                 | Improve accountability and administrative logging      |

### Conclusion

The assessment identifies 12 potential threats across
all six STRIDE categories and covers all six system
components identified during Task 1.

Borrower data disclosure and administrative privilege
escalation represent the highest-ranked risks, with
scores of 20 out of 25.

These risks should receive priority during subsequent
ISO 27001 Annex A control mapping and evidence collection.

The rankings represent estimated inherent risks within
a fictional environment. Residual risks will require
reassessment after relevant controls are evaluated.

## 8. ISO 27001 Annex A Control Mapping

The following table links the identified STRIDE risks
to relevant ISO/IEC 27001:2022 Annex A controls
selected during Task 3.

| Risk ID | Mapped Annex A Controls                                               |
| ------- | --------------------------------------------------------------------- |
| R-01    | A.5.16, A.5.17, A.8.5                                                 |
| R-02    | A.5.19, A.5.20, A.8.5, A.8.24, A.8.26                                 |
| R-03    | A.8.26, A.8.29                                                        |
| R-04    | A.5.18, A.5.33, A.8.2, A.8.15, A.8.24, A.8.26                         |
| R-05    | A.5.20, A.5.33, A.8.15                                                |
| R-06    | A.5.33, A.8.15, A.8.16                                                |
| R-07    | A.5.15, A.5.17, A.5.18, A.5.34, A.8.3, A.8.12, A.8.20, A.8.24, A.8.29 |
| R-08    | A.5.34, A.8.1, A.8.12, A.8.24, A.8.29                                 |
| R-09    | A.8.6, A.8.16, A.8.20                                                 |
| R-10    | A.8.6, A.8.16, A.8.20                                                 |
| R-11    | A.5.15, A.5.16, A.5.18, A.8.2, A.8.3, A.8.5, A.8.16, A.8.26, A.8.29   |
| R-12    | A.5.15, A.5.18, A.8.2, A.8.3, A.8.16, A.8.26, A.8.29                  |

All 12 risks are mapped to relevant security controls.

Detailed mitigation explanations, simulated implementation
statuses and audit evidence requirements are documented
in the [Control Implementation Matrix](control-matrix.md).

The original inherent risk scores remain unchanged.
Control mapping does not establish control effectiveness
or verified residual risk reduction.

## 9. References

- [Microsoft Threat Modeling](https://learn.microsoft.com/azure/security/develop/threat-modeling-tool-threats)
- [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)
- [OWASP Threat Modeling Example](https://github.com/OWASP/DevSecOpsGuideline/blob/master/current-version/2-Process/2-1-Design/2-1-1-Threat-modeling.md)
- [OWASP Threat Model Library](https://owasp.org/projects/threat-model-library)

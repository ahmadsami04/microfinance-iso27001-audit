---
title: Executive Summary and Audit Readiness Report
---

# MicroLend

## ISO/IEC 27001:2022 Audit Readiness Report

**Prepared for:** Board of Directors and Senior Management

**Prepared by:** Ahmad Sami

**Project:** Ezitech Cybersecurity Internship

**Assessment Date:** 5 December 2026

**Version:** 1.0

**Assessment Type:** Fictional Case Study

---

## 1. Executive Summary

MicroLend is a fictional digital lending platform
serving 40,000 borrowers through web and Android
applications.

This assessment evaluates the organization's
information security risks, existing security
measures and preparedness for an ISO 27001 audit.

The primary objective is to protect borrower
information, maintain accurate financial records
and ensure reliable lending and repayment services.

### Key Assessment Findings

| Assessment Metric                   | Result     |
| ----------------------------------- | ---------- |
| System components assessed          | 6          |
| Identified security risks           | 12         |
| Critical risks                      | 2          |
| High risks                          | 9          |
| Medium risks                        | 1          |
| Selected security controls          | 20         |
| Fully implemented controls          | 1          |
| Partially implemented controls      | 14         |
| Not implemented controls            | 5          |
| Sample evidence artifacts           | 20         |
| Successful evidence integrity tests | 6 out of 6 |

### Key Business Concerns

The two most significant risks are unauthorized
disclosure of borrower information and unauthorized
access to administrative functions.

These risks could expose sensitive financial
information, enable fraudulent activities,
disrupt business operations and damage
customer confidence.

The assessment also identifies weaknesses in
supplier security agreements, service availability,
data protection, security monitoring and
application security testing.

### Overall Audit Readiness

**Readiness Assessment: NOT YET READY**

Although the assessment documentation and sample
evidence collection are complete, 19 of the
20 selected security controls require implementation
or improvement under the fictional assessment baseline.

The evidence integrity verification mechanism
successfully passed all six planned tests.

However, successful file integrity verification
does not demonstrate that the underlying security
controls are operational or effective.

### Executive Recommendation

The board should prioritize the protection of
borrower information and administrative access,
allocate resources to address identified security
gaps and assign clear responsibilities for
remediation activities.

MicroLend should complete the necessary improvements,
collect genuine implementation evidence and reassess
security risks before proceeding with a formal
certification audit.

This report represents an educational assessment
of a fictional organization, not a formal
certification decision.

---

## 2. Audit Scope

### 2.1 Assessment Objective

The assessment focuses on protecting borrower
information, maintaining accurate financial
records and ensuring the availability of
digital lending services.

It evaluates information security risks and
identifies relevant ISO/IEC 27001:2022
security controls and evidence requirements.

### 2.2 Systems Within Scope

| System Component              | Business Function                                   |
| ----------------------------- | --------------------------------------------------- |
| Web Server                    | Provides online lending services                    |
| Android Application           | Provides mobile access to lending services          |
| API Gateway                   | Connects customer applications to internal services |
| Backend Application Services  | Processes accounts, loans and repayments            |
| Database                      | Stores borrower and financial information           |
| Payment Processor Integration | Supports digital payment processing                 |

### 2.3 Information Assets

The assessment covers the following information:

- Borrower personal information.
- Account credentials and authentication information.
- Loan applications and financial records.
- Repayment and transaction records.
- Application and security logs.

### 2.4 Business Processes

The assessment includes borrower registration,
loan processing, account management, digital
repayments, access management, security monitoring,
data backup and third-party service management.

### 2.5 Scope Exclusions

The following areas are excluded from direct
assessment:

- Payment processor internal infrastructure.
- Borrower-owned personal device infrastructure.
- Unrelated corporate systems.
- External internet service provider infrastructure.
- Unrelated physical offices and facilities.

However, security risks arising from external
dependencies and supplier relationships remain
within the assessment scope.

### 2.6 Assessment Limitations

MicroLend is a fictional organization.
The assessment is based on simulated systems,
business processes and security conditions.

No production systems, actual borrower records
or operational security controls have been examined.

Further details are available in the
[Audit Scope](scope.html) and
[System Inventory](inventory.html).

---

## 3. Key Security Risks

### 3.1 Risk Assessment Overview

The assessment identified 12 potential security
risks affecting MicroLend's lending operations.

Each risk was evaluated using a five-point
likelihood scale and a five-point impact scale.

The resulting risk scores range from 1 to 25.

| Risk Level | Number of Risks | Percentage |
| ---------- | --------------- | ---------- |
| Critical   | 2               | 16.67%     |
| High       | 9               | 75.00%     |
| Medium     | 1               | 8.33%      |
| Low        | 0               | 0.00%      |
| Total      | 12              | 100.00%    |

Eleven of the twelve identified risks are
classified as High or Critical and require
prioritized management attention.

### 3.2 Critical Business Risks

#### R-07 - Borrower Data Disclosure

**Risk Score: 20/25 - Critical**

Unauthorized access to sensitive borrower and
financial information could potentially affect
records belonging to 40,000 borrowers.

Potential business consequences include:

- Exposure of personal and financial information.
- Identity theft and financial harm.
- Loss of borrower confidence.
- Reputational damage.
- Potential legal and regulatory consequences.

Management should prioritize information access
restrictions, privacy protection, encryption
and data leakage prevention.

#### R-11 - Unauthorized Administrative Access

**Risk Score: 20/25 - Critical**

An unauthorized user could obtain administrative
permissions and gain access to sensitive business
functions.

Potential business consequences include:

- Unauthorized changes to financial records.
- Fraudulent administrative activities.
- Exposure of borrower information.
- Disruption of critical lending operations.

Management should prioritize administrative
access restrictions, stronger authentication,
security monitoring and application security testing.

### 3.3 High and Medium Priority Risks

| Risk ID | Business Risk                                      | Score | Level  | Potential Business Impact                          |
| ------- | -------------------------------------------------- | ----- | ------ | -------------------------------------------------- |
| R-01    | Borrower account impersonation                     | 16    | High   | Account misuse and fraudulent loan applications    |
| R-02    | Payment processor impersonation                    | 15    | High   | False payment confirmations and financial losses   |
| R-03    | Loan application tampering                         | 16    | High   | Fraudulent loan approvals                          |
| R-04    | Financial record tampering                         | 15    | High   | Incorrect balances and repayment records           |
| R-05    | Repayment disputes                                 | 12    | High   | Financial disputes and reconciliation problems     |
| R-06    | Untraceable administrative changes                 | 9     | Medium | Reduced accountability and delayed investigations  |
| R-08    | Mobile data exposure                               | 12    | High   | Exposure of sensitive borrower information         |
| R-09    | Disruption of application interfaces               | 16    | High   | Interruption of lending and repayment services     |
| R-10    | Web application unavailability                     | 16    | High   | Borrowers unable to access online services         |
| R-12    | Unauthorized access to restricted system functions | 15    | High   | Unauthorized transactions and information exposure |

### 3.4 Business Risk Priorities

Management should address the two critical risks
first, followed by the high-risk weaknesses
affecting financial integrity, borrower accounts
and service availability.

The medium-risk weakness should also be addressed
to strengthen administrative accountability.

### 3.5 Risk Assessment Limitations

The risk scores represent estimated inherent risks,
before considering the effectiveness of security
controls.

No actual security incidents or vulnerabilities
have been confirmed.

Remaining risks must be reassessed after security
improvements have been implemented and tested.

Further details are available in the
[STRIDE Risk Register](risk-register.html).

---

# MicroLend - ISO 27001 Audit Scope

## 1. Introduction

MicroLend is a fictional microfinance lending platform
serving 40,000 borrowers through a web application and
an Android mobile application.

The organization has no prior security assessment.
This document defines the boundaries of its proposed
Information Security Management System (ISMS) audit
readiness assessment.

## 2. Audit Objective

The objective is to assess information security risks,
identify applicable ISO/IEC 27001:2022 Annex A controls
and determine the evidence required to demonstrate
control implementation.

The assessment focuses on protecting the confidentiality,
integrity and availability of borrower information,
financial records and lending services.

## 3. In-Scope Components

| Asset ID | Component                                 | Scope Justification                                                     |
| -------- | ----------------------------------------- | ----------------------------------------------------------------------- |
| SYS-01   | Web Server                                | Hosts borrower-facing lending services                                  |
| SYS-02   | Android Application                       | Processes borrower requests and information                             |
| SYS-03   | API Gateway                               | Manages communication between clients and backend services              |
| SYS-04   | Backend Application Services              | Processes authentication, loans and repayments                          |
| SYS-05   | Database                                  | Stores sensitive borrower and financial records                         |
| SYS-06   | Third-Party Payment Processor Integration | Handles payment requests, responses and supplier-related security risks |

## 4. In-Scope Information Assets

- Borrower personal information.
- Authentication credentials and password hashes.
- Loan applications and financial records.
- Repayment and transaction records.
- Application and security logs.

## 5. In-Scope Business Processes

- Borrower registration and authentication.
- Loan application and processing.
- Loan account management.
- Digital repayment processing.
- Access control and user management.
- Security monitoring and incident management.
- Data backup and recovery.
- Third-party payment service management.

## 6. In-Scope Organizational Responsibilities

- Infrastructure Team.
- Mobile Development Team.
- Backend Development Team.
- Database Administration Team.
- Information Security and Management functions.
- Third-party supplier management.

## 7. Out-of-Scope Items

| Item                                              | Justification                                                              |
| ------------------------------------------------- | -------------------------------------------------------------------------- |
| Payment processor internal infrastructure         | Operated and controlled by an external service provider                    |
| Borrower-owned personal devices                   | Device hardware and unrelated applications are not controlled by MicroLend |
| Unrelated corporate systems                       | Do not directly support the lending platform                               |
| External internet service provider infrastructure | Operated outside MicroLend's direct control                                |
| Unrelated physical offices and facilities         | Not involved in the operation or security of the lending platform          |

Exclusions do not remove responsibility for assessing
security risks arising from external dependencies,
supplier relationships or interfaces with in-scope systems.

## 8. Scope Boundaries and Interfaces

The assessment covers the MicroLend-managed applications,
server infrastructure, backend services, databases and
their supporting security processes.

The Android application is included in scope, while
borrower-owned device infrastructure is excluded from
direct organizational control.

The third-party payment processor integration is included
in scope. The provider's internal infrastructure is
excluded from direct assessment, but supplier security
risks and contractual responsibilities remain in scope.

## 9. Assumptions and Limitations

- MicroLend is a fictional organization.
- All assets, roles and business processes are simulated.
- No real borrower information is used.
- The hosting environment and physical locations have
  not been specified.
- No security controls are assumed to be verified.
- This project demonstrates audit readiness and does not
  constitute formal ISO 27001 certification.

## 10. Scope Statement

The proposed ISMS assessment covers the information
assets, applications, infrastructure, personnel,
processes and external interfaces supporting MicroLend's
digital microfinance lending services for 40,000 borrowers.

The assessment includes the management of information
security risks associated with third-party dependencies
and the protection of borrower and financial information.

## 11. Document Control

| Field    | Details                          |
| -------- | -------------------------------- |
| Document | ISO 27001 Audit Scope            |
| Version  | 1.0                              |
| Status   | Draft                            |
| Standard | ISO/IEC 27001:2022               |
| Project  | Ezitech Cybersecurity Internship |
| Task     | Task 1                           |

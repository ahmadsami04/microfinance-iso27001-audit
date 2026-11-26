# MicroLend - System Inventory

## 1. Platform Overview

MicroLend is a fictional microfinance lending platform serving
40,000 borrowers through a web application and an Android
mobile application.

The platform supports borrower registration, authentication,
loan applications, loan management and digital repayments.

## 2. System Component Inventory

| Asset ID | Component                     | Role                                                        | Data Flow                                                                           | Responsible Owner            | Criticality |
| -------- | ----------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------------- | ---------------------------- | ----------- |
| SYS-01   | Web Server                    | Hosts the borrower web application                          | Receives HTTPS requests from borrowers and communicates with the API gateway        | Infrastructure Team          | High        |
| SYS-02   | Android Application           | Provides mobile access to lending services                  | Sends borrower credentials, loan requests and repayment requests to the API gateway | Mobile Development Team      | High        |
| SYS-03   | API Gateway                   | Routes and manages API requests                             | Receives web and mobile requests and forwards them to backend services              | Backend Team                 | Critical    |
| SYS-04   | Backend Application Services  | Handles authentication, loan processing and repayment logic | Exchanges information with the API gateway, database and payment processor          | Backend Team                 | Critical    |
| SYS-05   | Database                      | Stores borrower, loan and repayment records                 | Receives authorized read and write requests from backend services                   | Database Administration Team | Critical    |
| SYS-06   | Third-Party Payment Processor | Processes digital loan repayments                           | Receives payment requests and returns transaction status to backend services        | External Payment Provider    | Critical    |

## 3. Information Assets

| Asset ID | Information Asset                              | Classification |
| -------- | ---------------------------------------------- | -------------- |
| DATA-01  | Borrower personal information                  | Confidential   |
| DATA-02  | Authentication credentials and password hashes | Restricted     |
| DATA-03  | Loan applications and financial records        | Restricted     |
| DATA-04  | Repayment and transaction records              | Restricted     |
| DATA-05  | Application and security logs                  | Confidential   |

## 4. System Dependencies

- Internet connectivity for web and mobile access.
- API gateway for request routing.
- Backend services for lending operations.
- Database for persistent information storage.
- Third-party payment processor for digital repayments.

## 5. Assumptions

- The platform and all listed assets are fictional.
- All responsible owners are hypothetical organizational roles.
- No real borrower information or credentials are included.
- HTTPS is assumed for external communications.
- Payment card details are handled by the external payment
  processor and are not stored by MicroLend.
- Security control implementation has not yet been verified.

This inventory establishes the foundation for subsequent
STRIDE threat modelling, risk assessment and ISO 27001:2022
Annex A control mapping.

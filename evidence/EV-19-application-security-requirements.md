# EV-19 - Sample Application Security Requirements

## Evidence Details

| Attribute             | Details                                    |
| --------------------- | ------------------------------------------ |
| Evidence ID           | EV-19                                      |
| Annex A Control       | A.8.26 - Application security requirements |
| Related Risks         | R-02, R-03, R-04, R-11, R-12               |
| Evidence Owner        | Application Security Engineer              |
| Process               | Secure application development             |
| Implementation Status | Partial                                    |
| Classification        | Fictional sample                           |

## 1. Sample Application Security Requirements

| Requirement ID | Security Requirement                          | Simulated Status |
| -------------- | --------------------------------------------- | ---------------- |
| ASR-01         | Validate borrower-submitted information       | Partial          |
| ASR-02         | Enforce server-side authorization             | Partial          |
| ASR-03         | Protect financial transaction integrity       | Partial          |
| ASR-04         | Authenticate payment processor messages       | Incomplete       |
| ASR-05         | Restrict privileged API operations            | Partial          |
| ASR-06         | Prevent unauthorized loan record modification | Partial          |
| ASR-07         | Protect authentication information            | Implemented      |

## 2. Sample Validation Test Cases

| Test ID | Verification Activity                            | Expected Result      | Simulated Result |
| ------- | ------------------------------------------------ | -------------------- | ---------------- |
| AV-01   | Submit invalid loan application data             | Reject invalid input | Partial          |
| AV-02   | Attempt unauthorized record modification         | Deny request         | Partial          |
| AV-03   | Submit unauthenticated payment callback          | Reject callback      | Partial          |
| AV-04   | Attempt unauthorized administrative access       | Deny request         | Partial          |
| AV-05   | Attempt privileged API access without permission | Deny request         | Not Tested       |

## 3. Implementation Gap

Basic application security requirements are
assumed to exist, but their coverage and
verification remain incomplete.

## 4. Recommended Corrective Actions

- Define comprehensive application security requirements.
- Validate all untrusted input on the server.
- Enforce authorization on protected resources.
- Verify financial transaction integrity.
- Establish security acceptance criteria before release.

## 5. Verification Procedure

- Review approved application security requirements.
- Map requirements to identified security risks.
- Inspect relevant application security configurations.
- Execute controlled validation and authorization tests.
- Document unresolved security requirements.

## 6. Evidence Limitation

All requirements and test outcomes are fictional
examples. No actual lending application source code
or production environment has been tested.

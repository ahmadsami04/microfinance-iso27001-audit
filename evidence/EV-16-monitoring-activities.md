# EV-16 - Proposed Security Monitoring Plan

## Evidence Details

| Attribute             | Details                                    |
| --------------------- | ------------------------------------------ |
| Evidence ID           | EV-16                                      |
| Annex A Control       | A.8.16 - Monitoring activities             |
| Related Risks         | R-06, R-09, R-10, R-11, R-12               |
| Evidence Owner        | IT Security Manager                        |
| Process               | Security monitoring and incident detection |
| Implementation Status | Not Implemented                            |
| Classification        | Fictional remediation template             |
| Approval Status       | Draft - Not Approved                       |

## 1. Purpose

Establish centralized security monitoring to detect
suspicious activities, unauthorized access and
abnormal system behavior.

## 2. Proposed Monitoring Rules

| Rule ID | Monitoring Activity                  | Proposed Action            |
| ------- | ------------------------------------ | -------------------------- |
| MON-01  | Repeated authentication failures     | Generate security alert    |
| MON-02  | Abnormal API request volume          | Investigate traffic        |
| MON-03  | Unauthorized administrative activity | Generate critical alert    |
| MON-04  | Unexpected privilege changes         | Review account permissions |
| MON-05  | Web service availability failure     | Notify infrastructure team |

## 3. Sample Alert Templates

| Alert ID | Event                             | Severity | Status       |
| -------- | --------------------------------- | -------- | ------------ |
| ALT-001  | Excessive authentication failures | High     | Example only |
| ALT-002  | Unexpected administrative access  | Critical | Example only |
| ALT-003  | Abnormal API traffic              | High     | Example only |

## 4. Proposed Incident Detection Records

| Test ID | Verification Activity                   | Result     |
| ------- | --------------------------------------- | ---------- |
| MT-01   | Detect repeated authentication failures | Not Tested |
| MT-02   | Detect abnormal API traffic             | Not Tested |
| MT-03   | Detect unauthorized privilege changes   | Not Tested |
| MT-04   | Generate and escalate security alerts   | Not Tested |

## 5. Implementation Gap

Centralized security monitoring is assumed
to be absent from the fictional environment.

## 6. Recommended Corrective Actions

- Establish centralized security monitoring.
- Collect logs from relevant system components.
- Configure security alert rules.
- Define incident escalation responsibilities.
- Test monitoring and detection capabilities.

## 7. Verification Procedure

- Review approved monitoring rules.
- Inspect monitoring configuration.
- Generate controlled synthetic security events.
- Verify alert generation and escalation.
- Review incident detection records.

## 8. Evidence Limitation

This document is a fictional remediation template.
No actual monitoring system has been implemented
or tested. Sample alerts are illustrative only.

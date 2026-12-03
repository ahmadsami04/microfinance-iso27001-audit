# EV-13 - Proposed Capacity Management Plan

## Evidence Details

| Attribute             | Details                                       |
| --------------------- | --------------------------------------------- |
| Evidence ID           | EV-13                                         |
| Annex A Control       | A.8.6 - Capacity management                   |
| Related Risks         | R-09, R-10                                    |
| Evidence Owner        | IT Infrastructure Manager                     |
| Process               | Capacity planning and availability management |
| Implementation Status | Not Implemented                               |
| Classification        | Fictional remediation template                |
| Approval Status       | Draft - Not Approved                          |

## 1. Purpose

Establish proposed capacity management measures
to maintain the availability of MicroLend web
applications and API services.

## 2. Proposed Capacity Monitoring Plan

| Resource           | Proposed Threshold    | Required Action            |
| ------------------ | --------------------- | -------------------------- |
| CPU utilization    | Above 80%             | Investigate resource usage |
| Memory utilization | Above 85%             | Review memory allocation   |
| Disk utilization   | Above 80%             | Review storage capacity    |
| API response time  | Above 2 seconds       | Investigate performance    |
| Request volume     | Above approved limits | Apply traffic restrictions |

## 3. Proposed Rate-Limit Configuration

| Service                | Proposed Limit                                 | Status   |
| ---------------------- | ---------------------------------------------- | -------- |
| Login endpoint         | 10 requests per minute per client IP           | Proposed |
| General API            | 100 requests per minute per authenticated user | Proposed |
| Public web application | 120 requests per minute per client IP          | Proposed |

These limits are illustrative and must be validated
through performance testing before implementation.

## 4. Proposed Load Test Report

| Test ID | Verification Activity                    | Result     |
| ------- | ---------------------------------------- | ---------- |
| CM-01   | Normal web application traffic           | Not Tested |
| CM-02   | Peak API request volume                  | Not Tested |
| CM-03   | Sustained high resource utilization      | Not Tested |
| CM-04   | Rate-limit enforcement                   | Not Tested |
| CM-05   | Service recovery after excessive traffic | Not Tested |

## 5. Implementation Gap

Formal capacity planning, resource monitoring
thresholds and load testing are assumed to be absent.

## 6. Recommended Corrective Actions

- Establish resource monitoring thresholds.
- Implement appropriate API rate limits.
- Conduct controlled load testing.
- Document capacity requirements and growth forecasts.
- Review system availability periodically.

## 7. Verification Procedure

- Review the approved capacity management plan.
- Inspect resource monitoring configuration.
- Verify rate-limit enforcement.
- Examine completed load test reports.
- Confirm that capacity issues have assigned owners.

## 8. Evidence Limitation

This document is a fictional remediation template.
All thresholds and rate limits are proposed examples.

No actual load testing has been performed.
This artifact does not demonstrate implemented
capacity management or verified control effectiveness.

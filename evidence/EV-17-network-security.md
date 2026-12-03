# EV-17 - Sample Network Security Assessment

## Evidence Details

| Attribute             | Details                        |
| --------------------- | ------------------------------ |
| Evidence ID           | EV-17                          |
| Annex A Control       | A.8.20 - Networks security     |
| Related Risks         | R-07, R-09, R-10               |
| Evidence Owner        | Network Security Administrator |
| Process               | Network security management    |
| Implementation Status | Partial                        |
| Classification        | Fictional sample               |

## 1. Sample Firewall Rules

| Rule ID | Source                            | Destination              | Service                        | Action |
| ------- | --------------------------------- | ------------------------ | ------------------------------ | ------ |
| FW-01   | Internet                          | SYS-01 Web Server        | HTTPS                          | Allow  |
| FW-02   | Authorized web and mobile clients | SYS-03 API Gateway       | HTTPS                          | Allow  |
| FW-03   | SYS-03 API Gateway                | SYS-04 Backend Services  | Authorized application traffic | Allow  |
| FW-04   | SYS-04 Backend Services           | SYS-05 Database          | Authorized database traffic    | Allow  |
| FW-05   | Internet                          | SYS-05 Database          | All traffic                    | Deny   |
| FW-06   | SYS-04 Backend Services           | SYS-06 Payment Processor | HTTPS                          | Allow  |

These rules represent simplified logical network
security requirements rather than an actual
production firewall configuration.

## 2. Simulated Network Security Test Results

| Test ID | Verification Activity                      | Simulated Result |
| ------- | ------------------------------------------ | ---------------- |
| NS-01   | Allow authorized HTTPS traffic             | Pass             |
| NS-02   | Block direct internet access to database   | Pass             |
| NS-03   | Restrict unauthorized internal connections | Partial          |
| NS-04   | Verify advanced traffic protection         | Fail             |
| NS-05   | Verify denial-of-service protection        | Not Tested       |

## 3. Implementation Gap

Basic network filtering is assumed to exist,
but advanced traffic protection and internal
network restrictions remain incomplete.

## 4. Recommended Corrective Actions

- Review firewall rules periodically.
- Restrict unnecessary network connections.
- Strengthen internal network segmentation.
- Implement appropriate denial-of-service protection.
- Monitor suspicious network traffic.

## 5. Verification Procedure

- Review approved firewall configurations.
- Compare permitted connections with the data flow diagram.
- Test authorized and unauthorized network connections.
- Review network protection and traffic monitoring.
- Document exceptions and corrective actions.

## 6. Evidence Limitation

All firewall rules and test results are fictional.
No production network or firewall has been examined.

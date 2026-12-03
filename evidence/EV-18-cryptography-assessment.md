# EV-18 - Sample Cryptography Assessment

## Evidence Details

| Attribute             | Details                                     |
| --------------------- | ------------------------------------------- |
| Evidence ID           | EV-18                                       |
| Annex A Control       | A.8.24 - Use of cryptography                |
| Related Risks         | R-02, R-04, R-07, R-08                      |
| Evidence Owner        | Information Security Engineer               |
| Process               | Encryption and cryptographic key management |
| Implementation Status | Partial                                     |
| Classification        | Fictional sample                            |

## 1. Sample Cryptographic Configuration

| Security Measure                 | Simulated Status  |
| -------------------------------- | ----------------- |
| HTTPS communication              | Enabled           |
| TLS 1.2 and TLS 1.3              | Assumed supported |
| Secure password hashing          | Enabled           |
| Database encryption at rest      | Incomplete        |
| Mobile sensitive data encryption | Incomplete        |
| Payment message signing          | Incomplete        |
| Formal key management procedures | Incomplete        |

## 2. Sample Key Management Policy

The following requirements represent proposed
improvements to cryptographic key management:

- Restrict access to cryptographic keys.
- Store keys separately from protected information.
- Use approved cryptographic algorithms.
- Rotate and revoke keys according to approved procedures.
- Replace compromised keys promptly.
- Prevent disclosure of keys in source code and logs.

## 3. Simulated Cryptographic Test Results

| Test ID | Verification Activity                     | Simulated Result |
| ------- | ----------------------------------------- | ---------------- |
| CR-01   | Verify encrypted external communication   | Pass             |
| CR-02   | Verify secure password hashing            | Pass             |
| CR-03   | Verify database encryption at rest        | Partial          |
| CR-04   | Verify mobile storage encryption          | Partial          |
| CR-05   | Verify payment message signing            | Fail             |
| CR-06   | Verify approved key management procedures | Not Tested       |

## 4. Implementation Gap

HTTPS communication is assumed to be enabled.
Storage encryption, payment message signing
and formal key management remain incomplete.

## 5. Recommended Corrective Actions

- Complete encryption of sensitive stored information.
- Implement payment message authentication.
- Establish approved key management procedures.
- Review TLS configuration periodically.
- Verify cryptographic protection through testing.

## 6. Verification Procedure

- Review sanitized TLS configuration.
- Inspect database and mobile encryption settings.
- Verify payment message signature validation.
- Review approved key management documentation.
- Examine cryptographic security test results.

## 7. Evidence Limitation

All configuration settings and test results are
simulated. No actual cryptographic keys, secrets
or production configurations are included.

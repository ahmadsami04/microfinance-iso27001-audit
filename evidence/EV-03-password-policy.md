# EV-03 - Sample Authentication Information Policy

## Evidence Details

| Attribute             | Details                               |
| --------------------- | ------------------------------------- |
| Evidence ID           | EV-03                                 |
| Annex A Control       | A.5.17 - Authentication information   |
| Related Risks         | R-01, R-07                            |
| Evidence Owner        | Information Security Manager          |
| Process               | Authentication information management |
| Implementation Status | Implemented                           |
| Classification        | Fictional sample                      |

## 1. Sample Password Policy

- Passwords must never be stored in plaintext.
- Passwords must be protected using secure salted hashing.
- Authentication secrets must not appear in application logs.
- Password reset tokens must expire after use or timeout.
- Compromised credentials must be replaced promptly.

## 2. Sample Authentication Configuration

| Configuration                 | Sample Setting |
| ----------------------------- | -------------- |
| Password hashing              | Argon2id       |
| Unique password salts         | Enabled        |
| Plaintext password storage    | Disabled       |
| Password reset token validity | 15 minutes     |
| Credential logging            | Disabled       |
| Secret storage                | Restricted     |

## 3. Implementation Assessment

Secure password hashing and secret handling are assumed
to be implemented in the fictional MicroLend environment.

## 4. Verification Procedure

- Review sanitized authentication configuration.
- Confirm secure password hashing and unique salts.
- Inspect logs for exposed authentication information.
- Test password reset token expiration.

## 5. Evidence Limitation

These configuration values are simulated examples.
Actual implementation and effectiveness have not
been independently verified.

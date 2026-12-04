---
title: Integrity Verification Results
---

# MicroLend Evidence Integrity Verification Results

## 1. Test Overview

| Attribute            | Details                     |
| -------------------- | --------------------------- |
| Test Date            | 4 December 2026             |
| Project              | MicroLend ISO 27001 Audit   |
| Environment          | Windows PowerShell          |
| Programming Language | Python                      |
| Hash Algorithm       | SHA-256                     |
| Evidence Artifacts   | 20                          |
| Verification Script  | scripts/verify_hashes.py    |
| Integrity Manifest   | evidence/hash-manifest.json |

## 2. Objective

Verify that the evidence integrity mechanism detects
modified, missing and unexpected evidence artifacts
and rejects an invalid integrity manifest.

## 3. Actual Test Results

| Test ID | Test Scenario                          | Actual Result                    | Exit Code | Outcome |
| ------- | -------------------------------------- | -------------------------------- | --------- | ------- |
| IV-01   | Verify original evidence artifacts     | 20 passed, 0 failed              | 0         | PASS    |
| IV-02   | Modify EV-01                           | 19 passed, 1 hash mismatch       | 1         | PASS    |
| IV-03   | Temporarily remove EV-02               | 19 passed, 1 missing file        | 1         | PASS    |
| IV-04   | Introduce unexpected EV-21             | 20 passed, 1 unexpected artifact | 1         | PASS    |
| IV-05   | Corrupt integrity manifest             | Invalid manifest detected        | 1         | PASS    |
| IV-06   | Restore original evidence and manifest | 20 passed, 0 failed              | 0         | PASS    |

## 4. Single-File Tampering Test

The EV-01 access control policy was deliberately
modified by appending a simulated tampering message.

The verification script:

- Identified the modified evidence filename.
- Reported a SHA-256 hash mismatch.
- Displayed the expected and actual hashes.
- Successfully verified the remaining 19 artifacts.
- Reported overall integrity verification failure.
- Returned exit code 1.

The original file was subsequently restored
and successfully verified against the original hash.

## 5. Missing File Detection

EV-02 was temporarily renamed to simulate
a missing evidence artifact.

The verification script identified the missing
file, reported the failure and returned exit code 1.

The original filename was subsequently restored.

## 6. Unexpected Artifact Detection

An additional EV-21 test artifact was introduced.

Although all 20 expected artifacts passed,
the script identified the unexpected artifact
and returned exit code 1.

The temporary artifact was subsequently removed.

## 7. Invalid Manifest Detection

The integrity manifest was temporarily replaced
with invalid JSON content.

The script reported an invalid manifest error
and returned exit code 1.

The original manifest was restored from its backup.

## 8. Final Verification Results

Total expected artifacts: 20

Passed: 20

Failed: 0

Unexpected artifacts: 0

Integrity verification: PASSED

Exit code: 0

## 9. Conclusion

All six planned integrity verification tests
produced their expected results.

The verification script successfully detects
modified and missing evidence artifacts,
unexpected artifacts and invalid manifest content.

The original evidence files and integrity manifest
were restored without regenerating the baseline hashes.

## 10. Limitations

The evidence artifacts represent fictional
assessment materials.

However, the integrity verification tests
documented in this report were actually executed
against the local evidence collection.

SHA-256 verification establishes file integrity
against a trusted baseline. It does not establish
evidence authenticity if both the evidence and
its manifest are compromised.

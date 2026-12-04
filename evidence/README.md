---
title: Evidence Collection Documentation
---

# MicroLend Evidence Collection Pack

## 1. Overview

This evidence collection pack supports the
MicroLend ISO/IEC 27001:2022 audit assessment.

It contains 20 sample evidence artifacts mapped
to the 20 Annex A controls selected in Task 3.

All evidence artifacts are fictional assessment
materials or proposed remediation templates.

## 2. Evidence Collection Objectives

- Maintain traceability between risks and controls.
- Identify evidence owners and associated processes.
- Document sample evidence and implementation gaps.
- Establish evidence integrity using SHA-256.
- Detect unauthorized evidence modifications.
- Support audit readiness assessment.

## 3. Evidence Collection Summary

| Metric                         | Total |
| ------------------------------ | ----- |
| Evidence artifacts             | 20    |
| Mapped Annex A controls        | 20    |
| Related security risks         | 12    |
| Implemented controls           | 1     |
| Partially implemented controls | 14    |
| Not implemented controls       | 5     |
| SHA-256 hashes                 | 20    |
| Successful integrity tests     | 6     |

## 4. Evidence Documentation

- [Evidence Register](evidence-register.html)
- [SHA-256 Integrity Manifest](hash-manifest.json)
- [Integrity Verification Results](verification-results.html)
- [Annex A Control Matrix](../control-matrix.html)
- [STRIDE Risk Register](../risk-register.html)
- [Return to Evidence Pack](../evidence-pack.html)

## 5. Evidence Collection Methodology

Evidence artifacts were developed using the
evidence requirements documented in the Task 3
control matrix.

Each artifact identifies:

- Unique evidence ID.
- Associated Annex A control.
- Related security risks.
- Evidence owner.
- Associated process.
- Implementation status.
- Verification procedure.
- Evidence limitations.

Controls marked Not Implemented are supported
by proposed remediation templates rather than
claims of successful implementation.

## 6. SHA-256 Integrity Verification

The integrity manifest contains the original
SHA-256 hash of each of the 20 evidence artifacts.

To verify the evidence collection, open a terminal
in the project root and execute:

```powershell
py scripts/verify_hashes.py
```

On systems where Python is available through
the python3 command, execute:

```bash
python3 scripts/verify_hashes.py
```

On Windows PowerShell, check the exit code:

```powershell
$LASTEXITCODE
```

| Exit Code | Meaning                       |
| --------- | ----------------------------- |
| 0         | Integrity verification passed |
| 1         | Integrity verification failed |

The verification script detects:

- Modified evidence files.
- Missing evidence files.
- Unexpected EV-prefixed Markdown artifacts.
- Invalid or missing integrity manifests.
- Duplicate or invalid manifest entries.

## 7. Hash Generation

The original integrity baseline was generated using:

```powershell
py scripts/generate_hashes.py
```

The generator prevents accidental overwriting
of an existing integrity manifest.

Baseline replacement must be reviewed and
authorized before generating new hashes.

Do not regenerate hashes simply to resolve
an integrity verification failure.

## 8. Integrity Testing Results

| Test Scenario                  | Exit Code | Test Outcome |
| ------------------------------ | --------- | ------------ |
| Original evidence verification | 0         | PASS         |
| Modified evidence file         | 1         | PASS         |
| Missing evidence file          | 1         | PASS         |
| Unexpected evidence artifact   | 1         | PASS         |
| Invalid manifest               | 1         | PASS         |
| Final restoration verification | 0         | PASS         |

All six tests were executed successfully.

The original evidence collection was restored
and all 20 artifacts passed final verification.

## 9. Evidence Handling Requirements

- Preserve original evidence files.
- Restrict unauthorized evidence modifications.
- Maintain a trusted integrity manifest.
- Investigate integrity verification failures.
- Document approved evidence changes.
- Maintain consistent LF line endings.

The integrity manifest covers EV-01 through EV-20.
Supporting documentation is outside this hash scope.

## 10. Assessment Limitations

All sample evidence artifacts are fictional.
No actual borrower information, confidential
records or production credentials are included.

The integrity tests were actually executed
against the local evidence collection.

Evidence integrity does not establish actual
control effectiveness or ISO 27001 compliance.

SHA-256 verification depends on a trusted
integrity manifest and does not independently
establish evidence authenticity.

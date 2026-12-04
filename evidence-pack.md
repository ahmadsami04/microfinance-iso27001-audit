---
title: Evidence Collection Pack
---

# MicroLend Evidence Collection Pack

## Overview

This evidence collection pack supports the
MicroLend ISO/IEC 27001:2022 audit assessment.

It contains 20 fictional evidence artifacts
mapped to 20 selected Annex A controls.

## Evidence Collection Summary

| Metric                     | Total |
| -------------------------- | ----- |
| Evidence artifacts         | 20    |
| Annex A controls covered   | 20    |
| Related security risks     | 12    |
| SHA-256 hashes             | 20    |
| Successful integrity tests | 6     |

## Evidence Documentation

- [Evidence Collection README](evidence/README.html)
- [Complete Evidence Register](evidence/evidence-register.html)
- [SHA-256 Integrity Manifest](evidence/hash-manifest.json)
- [Integrity Verification Results](evidence/verification-results.html)

## Integrity Verification Results

| Test Scenario                  | Exit Code | Outcome |
| ------------------------------ | --------- | ------- |
| Original evidence verification | 0         | PASS    |
| Modified file detection        | 1         | PASS    |
| Missing file detection         | 1         | PASS    |
| Unexpected artifact detection  | 1         | PASS    |
| Invalid manifest detection     | 1         | PASS    |
| Final restoration verification | 0         | PASS    |

All 20 original evidence artifacts passed
final SHA-256 integrity verification.

## Python Verification Tools

- [SHA-256 Hash Generator](https://github.com/ahmadsami04/microfinance-iso27001-audit/blob/main/scripts/generate_hashes.py)
- [Evidence Verification Script](https://github.com/ahmadsami04/microfinance-iso27001-audit/blob/main/scripts/verify_hashes.py)

## Assessment Limitations

All evidence artifacts are fictional assessment
materials or proposed remediation templates.

The integrity verification tests were actually
executed against the local evidence collection.

Evidence integrity does not establish actual
ISO 27001 compliance or control effectiveness.

## Related Documentation

- [Annex A Control Matrix](control-matrix.html)
- [STRIDE Risk Register](risk-register.html)
- [Return to Home](index.html)

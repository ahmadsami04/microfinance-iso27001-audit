import hashlib
import json
import re
from pathlib import Path

# Locate project files
ROOT_DIR = Path(__file__).resolve().parent.parent
EVIDENCE_DIR = ROOT_DIR / "evidence"
MANIFEST_FILE = EVIDENCE_DIR / "hash-manifest.json"


def verify_evidence():

    print("=" * 60)
    print("MICROLEND EVIDENCE INTEGRITY VERIFICATION")
    print("=" * 60)

    # Load and validate the manifest
    try:
        manifest = json.loads(
            MANIFEST_FILE.read_text(encoding="utf-8")
        )

        artifacts = manifest["artifacts"]

        if manifest["algorithm"] != "SHA-256":
            raise ValueError("Unsupported hash algorithm")

        if manifest["artifact_count"] != 20:
            raise ValueError("Incorrect artifact count")

        if not isinstance(artifacts, list) or len(artifacts) != 20:
            raise ValueError("Expected 20 manifest entries")

        expected_ids = {f"EV-{i:02d}" for i in range(1, 21)}
        actual_ids = set()
        filenames = set()

        for artifact in artifacts:
            evidence_id = artifact["evidence_id"]
            filename = artifact["filename"]
            expected_hash = artifact["sha256"]

            if not re.fullmatch(
                r"EV-\d{2}-[a-z0-9-]+\.md", filename
            ):
                raise ValueError("Invalid artifact filename")

            if filename[:5] != evidence_id:
                raise ValueError("Evidence ID mismatch")

            if evidence_id in actual_ids or filename in filenames:
                raise ValueError("Duplicate manifest entry")

            if not re.fullmatch(r"[0-9a-f]{64}", expected_hash):
                raise ValueError("Invalid SHA-256 hash")

            actual_ids.add(evidence_id)
            filenames.add(filename)

        if actual_ids != expected_ids:
            raise ValueError("Missing or unexpected evidence IDs")

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"[ERROR] Invalid or missing manifest: {error}")
        print("INTEGRITY VERIFICATION FAILED")
        return 1

    passed = 0
    failed = 0

    # Compare each artifact with its recorded hash
    for artifact in artifacts:

        filename = artifact["filename"]
        expected_hash = artifact["sha256"]
        file_path = EVIDENCE_DIR / filename

        if not file_path.is_file():
            print(f"[FAIL] {filename}")
            print("       Reason: File missing")
            failed += 1
            continue

        try:
            actual_hash = hashlib.sha256(
                file_path.read_bytes()
            ).hexdigest()

        except OSError as error:
            print(f"[FAIL] {filename}")
            print(f"       Reason: Unable to read file: {error}")
            failed += 1
            continue

        if actual_hash == expected_hash:
            print(f"[PASS] {filename}")
            passed += 1

        else:
            print(f"[FAIL] {filename}")
            print("       Reason: SHA-256 hash mismatch")
            print(f"       Expected: {expected_hash}")
            print(f"       Actual:   {actual_hash}")
            failed += 1

    # Detect unexpected evidence artifacts
    current_files = {
        file.name for file in EVIDENCE_DIR.glob("EV-*.md")
    }

    unexpected = current_files - filenames

    for filename in sorted(unexpected):
        print(f"[FAIL] Unexpected artifact: {filename}")

    # Display verification summary
    print("=" * 60)
    print(f"Total expected artifacts: {len(artifacts)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Unexpected artifacts: {len(unexpected)}")
    print("=" * 60)

    if failed > 0 or unexpected:
        print("INTEGRITY VERIFICATION FAILED")
        return 1

    print("INTEGRITY VERIFICATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(verify_evidence())
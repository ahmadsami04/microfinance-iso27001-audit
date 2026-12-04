import hashlib
import json
from pathlib import Path

# Locate the project and evidence directories
ROOT_DIR = Path(__file__).resolve().parent.parent
EVIDENCE_DIR = ROOT_DIR / "evidence"
MANIFEST_FILE = EVIDENCE_DIR / "hash-manifest.json"

# Locate all evidence artifacts
files = sorted(EVIDENCE_DIR.glob("EV-*.md"))

# Ensure all expected artifacts are present
expected_ids = {f"EV-{i:02d}" for i in range(1, 21)}
actual_ids = {file.name[:5] for file in files}

if len(files) != 20 or actual_ids != expected_ids:
    print("[ERROR] Expected exactly 20 unique evidence artifacts.")
    raise SystemExit(1)

# Prevent accidental replacement of the integrity baseline
if MANIFEST_FILE.exists():
    print("[ERROR] Manifest already exists.")
    print("Review and authorize any baseline replacement.")
    raise SystemExit(1)

# Prepare the manifest
manifest = {
    "project": "MicroLend ISO 27001 Audit",
    "algorithm": "SHA-256",
    "artifact_count": len(files),
    "artifacts": []
}

# Calculate the SHA-256 hash of each artifact
for file in files:
    file_bytes = file.read_bytes()

    if not file_bytes:
        print(f"[ERROR] Empty artifact: {file.name}")
        raise SystemExit(1)

    sha256_hash = hashlib.sha256(file_bytes).hexdigest()

    manifest["artifacts"].append({
        "evidence_id": file.name[:5],
        "filename": file.name,
        "sha256": sha256_hash
    })

    print(f"[HASHED] {file.name}")
    print(f"         {sha256_hash}")

# Save the manifest using consistent LF line endings
with MANIFEST_FILE.open(
    "x", encoding="utf-8", newline="\n"
) as output:
    json.dump(manifest, output, indent=4)
    output.write("\n")

print("\nSHA-256 manifest generated successfully.")
print(f"Total artifacts: {len(files)}")
print("Manifest: evidence/hash-manifest.json")
raise SystemExit(0)
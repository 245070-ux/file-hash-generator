#!/usr/bin/env python3
"""
File Hash Generator & Integrity Verifier
------------------------------------------
Generates SHA-256 hash of a file and verifies file integrity
by comparing against a known/expected hash.

Usage:
    python hash_generator.py generate <file_path>
    python hash_generator.py verify <file_path> <expected_hash>
"""

import hashlib
import sys
import os


def calculate_sha256(file_path, chunk_size=8192):
    """Calculate SHA-256 hash of a file by reading it in chunks
    (so even huge files don't blow up memory)."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()


def generate_mode(file_path):
    if not os.path.isfile(file_path):
        print(f"❌ Error: File not found -> {file_path}")
        return

    file_hash = calculate_sha256(file_path)
    print(f"\n📄 File: {file_path}")
    print(f"🔑 SHA-256: {file_hash}\n")


def verify_mode(file_path, expected_hash):
    if not os.path.isfile(file_path):
        print(f"❌ Error: File not found -> {file_path}")
        return

    actual_hash = calculate_sha256(file_path)
    expected_hash = expected_hash.strip().lower()

    print(f"\n📄 File: {file_path}")
    print(f"🔑 Expected Hash: {expected_hash}")
    print(f"🔑 Actual Hash:   {actual_hash}")

    if actual_hash == expected_hash:
        print("\n✅ MATCH — File integrity verified. File is unmodified.\n")
    else:
        print("\n⚠️  MISMATCH — File may be corrupted or tampered with!\n")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    mode = sys.argv[1].lower()

    if mode == "generate" and len(sys.argv) == 3:
        generate_mode(sys.argv[2])
    elif mode == "verify" and len(sys.argv) == 4:
        verify_mode(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()

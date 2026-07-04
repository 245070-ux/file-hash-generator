# File Hash Generator & Integrity Verifier

A simple Python CLI tool that generates SHA-256 hashes of files 
and verifies file integrity.

## Features
- Generate SHA-256 hash of any file
- Verify file integrity by comparing hashes
- Detects even the smallest change in a file

## Usage
Generate hash:
python hash_generator.py generate <file_path>

Verify hash:
python hash_generator.py verify <file_path> <expected_hash>

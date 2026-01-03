# Hash Generator

Generate MD5, SHA1, SHA256, and SHA512 hashes from text or files. Verify file integrity with hash comparison.

**More cybersecurity tools at [Entry To Cyber](https://entrytocyber.com)**

---

## Features

- Generate MD5, SHA1, SHA256, SHA512 hashes
- Hash text strings or files
- Generate all hash types at once
- Verify hashes for integrity checking
- Quiet mode for scripting

## Installation

```bash
git clone https://github.com/soufnow/hash-generator.git
cd hash-generator
```

No dependencies - Python 3.6+ only.

## Usage

### Hash Text

```bash
# SHA256 (default)
python hash_generator.py "hello world"

# MD5
python hash_generator.py "hello world" -a md5

# All algorithms
python hash_generator.py "hello world" --all
```

### Hash Files

```bash
# Hash a file
python hash_generator.py myfile.zip -f

# All hashes for a file
python hash_generator.py myfile.zip -f --all
```

### Verify Hashes

```bash
# Verify file integrity
python hash_generator.py myfile.zip -f -v abc123def456...

# Verify text
python hash_generator.py "hello" -v 2cf24dba5fb0a30e...
```

## Example Output

```
=======================================================
          HASH GENERATOR - All Algorithms
=======================================================

  Input: hello world

-------------------------------------------------------
  MD5      5eb63bbbe01eeed093cb22bb8f5acdc3
  SHA1     2aae6c35c94fcfb415dbe95f408b9ce91ee846ed
  SHA256   b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
  SHA512   309ecc489c12d6eb4cc40f50c902f2b4d0ed77ee5...

-------------------------------------------------------
  More tools: https://entrytocyber.com
=======================================================
```

## Options

| Flag | Description |
|------|-------------|
| `-a, --algorithm` | md5, sha1, sha256, sha512 (default: sha256) |
| `-f, --file` | Treat input as file path |
| `--all` | Generate all hash types |
| `-v, --verify` | Verify against expected hash |
| `-q, --quiet` | Output hash only |

## Use Cases

- **File Integrity**: Verify downloaded files match expected hashes
- **Password Storage**: Generate hashes for comparison (use with salt!)
- **Digital Forensics**: Calculate file hashes for evidence
- **Development**: Quick hash generation for testing

## Related Tools

- [Password Generator](https://github.com/soufnow/password-generator) - Secure password generation
- [Subnet Calculator](https://entrytocyber.com/subnet-mask-calculator.html) - Network subnetting
- [Entry To Cyber](https://entrytocyber.com) - Cybersecurity resources

## Author

**Soufiane Taoufik** - [entrytocyber.com](https://entrytocyber.com)

## License

MIT License

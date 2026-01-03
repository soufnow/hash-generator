#!/usr/bin/env python3
"""
Hash Generator - Generate MD5, SHA1, SHA256, SHA512 hashes from text or files.

Author: Soufiane Taoufik
Website: https://entrytocyber.com
"""

import argparse
import hashlib
import sys
import os


ALGORITHMS = ['md5', 'sha1', 'sha256', 'sha512']


def hash_text(text: str, algorithm: str) -> str:
    """Generate hash from text string."""
    h = hashlib.new(algorithm)
    h.update(text.encode('utf-8'))
    return h.hexdigest()


def hash_file(filepath: str, algorithm: str) -> str:
    """Generate hash from file contents."""
    h = hashlib.new(algorithm)
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()


def hash_all(text: str = None, filepath: str = None) -> dict:
    """Generate all supported hashes."""
    results = {}
    for algo in ALGORITHMS:
        if filepath:
            results[algo] = hash_file(filepath, algo)
        else:
            results[algo] = hash_text(text, algo)
    return results


def verify_hash(text: str = None, filepath: str = None, expected: str = None) -> tuple:
    """Verify a hash against expected value."""
    expected = expected.lower().strip()

    # Detect algorithm by hash length
    length_map = {32: 'md5', 40: 'sha1', 64: 'sha256', 128: 'sha512'}
    algo = length_map.get(len(expected))

    if not algo:
        return None, False, "Unknown hash format"

    if filepath:
        actual = hash_file(filepath, algo)
    else:
        actual = hash_text(text, algo)

    return algo, actual == expected, actual


def main():
    parser = argparse.ArgumentParser(
        description="Hash Generator - MD5, SHA1, SHA256, SHA512",
        epilog="More tools at: https://entrytocyber.com"
    )

    parser.add_argument("input", nargs="?", help="Text to hash or file path")
    parser.add_argument("-a", "--algorithm", choices=ALGORITHMS, default="sha256",
                        help="Hash algorithm (default: sha256)")
    parser.add_argument("-f", "--file", action="store_true",
                        help="Treat input as file path")
    parser.add_argument("--all", action="store_true",
                        help="Generate all hash types")
    parser.add_argument("-v", "--verify", metavar="HASH",
                        help="Verify against expected hash")
    parser.add_argument("-q", "--quiet", action="store_true",
                        help="Output hash only")

    args = parser.parse_args()

    # Interactive mode if no input
    if not args.input:
        if not args.quiet:
            print("\n" + "=" * 55)
            print("          HASH GENERATOR")
            print("=" * 55)

        args.input = input("\n  Enter text to hash: ").strip()
        if not args.input:
            print("Error: No input provided", file=sys.stderr)
            sys.exit(1)

    # Check if file exists when -f flag used
    if args.file:
        if not os.path.isfile(args.input):
            print(f"Error: File not found: {args.input}", file=sys.stderr)
            sys.exit(1)

    # Verify mode
    if args.verify:
        algo, match, actual = verify_hash(
            text=None if args.file else args.input,
            filepath=args.input if args.file else None,
            expected=args.verify
        )

        if args.quiet:
            print("OK" if match else "FAIL")
        else:
            print("\n" + "=" * 55)
            print("          HASH VERIFICATION")
            print("=" * 55)
            print(f"\n  Algorithm: {algo.upper()}")
            print(f"  Expected:  {args.verify.lower()}")
            print(f"  Actual:    {actual}")
            print(f"\n  Result:    {'✓ MATCH' if match else '✗ NO MATCH'}")
            print("\n" + "-" * 55)
            print("  More tools: https://entrytocyber.com")
            print("=" * 55 + "\n")

        sys.exit(0 if match else 1)

    # Generate hashes
    if args.all:
        results = hash_all(
            text=None if args.file else args.input,
            filepath=args.input if args.file else None
        )

        if args.quiet:
            for algo, h in results.items():
                print(f"{algo}:{h}")
        else:
            print("\n" + "=" * 55)
            print("          HASH GENERATOR - All Algorithms")
            print("=" * 55)
            if args.file:
                print(f"\n  File: {args.input}")
            else:
                display = args.input[:40] + "..." if len(args.input) > 40 else args.input
                print(f"\n  Input: {display}")
            print("\n" + "-" * 55)
            for algo, h in results.items():
                print(f"  {algo.upper():8} {h}")
            print("\n" + "-" * 55)
            print("  More tools: https://entrytocyber.com")
            print("=" * 55 + "\n")
    else:
        if args.file:
            result = hash_file(args.input, args.algorithm)
        else:
            result = hash_text(args.input, args.algorithm)

        if args.quiet:
            print(result)
        else:
            print("\n" + "=" * 55)
            print("          HASH GENERATOR")
            print("=" * 55)
            if args.file:
                print(f"\n  File:      {args.input}")
            else:
                display = args.input[:40] + "..." if len(args.input) > 40 else args.input
                print(f"\n  Input:     {display}")
            print(f"  Algorithm: {args.algorithm.upper()}")
            print(f"\n  Hash: {result}")
            print("\n" + "-" * 55)
            print("  More tools: https://entrytocyber.com")
            print("=" * 55 + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Format validators for wallet addresses (format only, not ownership)."""
import re, sys

EVM_RE = re.compile(r"^0x[0-9a-fA-F]{40}$")
BASE58 = set("123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz")

def is_evm(address):
    return bool(EVM_RE.match(address.strip()))

def is_solana(address):
    a = address.strip()
    return 32 <= len(a) <= 44 and all(c in BASE58 for c in a)

def detect(address):
    if is_evm(address):
        return "EVM"
    if is_solana(address):
        return "Solana"
    return "unknown"

if __name__ == "__main__":
    for addr in sys.argv[1:]:
        print(f"{addr} -> {detect(addr)}")

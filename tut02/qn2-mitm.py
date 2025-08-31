#!/usr/bin/env python3
from collections import defaultdict
from itertools import product
from os import urandom
from typing import List, Tuple
from zlib import crc32


class TinyCipher:
    """
    Minimalist cipher for demonstration purposes.
    DO NOT USE IN PRODUCTION.

    Features:
    - 1-byte keys (256 possibilities)
    - 4-byte blocks
    - AES S-box for nonlinearity
    - CRC32-based key scheduling
    """

    # AES S-box for demonstration purposes
    S_BOX = bytes.fromhex(
        "637c777bf26b6fc53001672bfed7ab76ca82c97dfa5947f0add4a2af9ca472c0"
        "b7fd9326363ff7cc34a5e5f171d8311504c723c31896059a071280e2eb27b275"
        "09832c1a1b6e5aa0523bd6b329e32f8453d100ed20fcb15b6acbbe394a4c58cf"
        "d0efaafb434d338545f9027f503c9fa851a3408f929d38f5bcb6da2110fff3d2"
        "cd0c13ec5f974417c4a77e3d645d197360814fdc222a908846eeb814de5e0bdb"
        "e0323a0a4906245cc2d3ac629195e479e7c8376d8dd54ea96c56f4ea657aae08"
        "ba78252e1ca6b4c6e8dd741f4bbd8b8a703eb5664803f60e613557b986c11d9e"
        "e1f8981169d98e949b1e87e9ce5528df8ca1890dbfe6426841992d0fb054bb16"
    )

    INV_S_BOX = bytes.fromhex(
        "52096ad53036a538bf40a39e81f3d7fb7ce339829b2fff87348e4344c4dee9cb"
        "547b9432a6c2233dee4c950b42fac34e082ea16628d924b2765ba2496d8bd125"
        "72f8f66486689816d4a45ccc5d65b6926c704850fdedb9da5e154657a78d9d84"
        "90d8ab008cbcd30af7e45805b8b34506d02c1e8fca3f0f02c1afbd0301138a6b"
        "3a9111414f67dcea97f2cfcef0b4e67396ac7422e7ad3585e2f937e81c75df6e"
        "47f11a711d29c5896fb7620eaa18be1bfc563e4bc6d279209adbc0fe78cd5af4"
        "1fdda8338807c731b11210592780ec5f60517fa919b54a0d2de57a9f93c99cef"
        "a0e03b4dae2af5b0c8ebbb3c83539961172b047eba77d626e169146355210c7d"
    )

    def __init__(self, key: int):
        """Initialize cipher with a 1-byte key."""
        if not 0 <= key <= 255:
            raise ValueError("Key must be a single byte (0-255)")
        self.round_key = crc32(key.to_bytes(4, "big"))

    def encrypt(self, ptxt: int) -> int:
        """Encrypt a 4-byte block."""
        # Apply S-box substitution
        block = ptxt.to_bytes(4, "big")
        substituted = bytearray(self.S_BOX[byte] for byte in block)

        # XOR with round key
        return int.from_bytes(substituted, "little") ^ self.round_key

    def decrypt(self, ctxt: int) -> int:
        """Decrypt a 4-byte block."""
        # Reverse XOR with round key
        block = (ctxt ^ self.round_key).to_bytes(4, "big")

        # Apply inverse S-box
        substituted = bytearray(self.INV_S_BOX[byte] for byte in block)
        return int.from_bytes(substituted, "little")


def _generate_test_case(num_keys: int) -> Tuple[Tuple[int, ...], int, int]:
    """Generate a random test case with the specified number of keys."""
    keys = tuple(int.from_bytes(urandom(1), "big") for _ in range(num_keys))
    ptxt = int.from_bytes(urandom(4), "big")

    # Apply encryption layers
    ctxt = ptxt
    for key in keys:
        ctxt = TinyCipher(key).encrypt(ctxt)

    return keys, ptxt, ctxt


def attack_2enc(ptxt: int, ctxt: int) -> List[Tuple[int, int]]:
    """
    Break double encryption: C = E_k2(E_k1(M))

    Complexity: O(2^n) instead of O(2^2n) brute force
    """
    forward_map = defaultdict(set)  # intermediate -> {k1}
    backward_map = defaultdict(set)  # intermediate -> {k2}

    # Forward direction: compute E_k1(M) for all k1
    for k1 in range(256):
        intermediate = TinyCipher(k1).encrypt(ptxt)
        forward_map[intermediate].add(k1)

    # Backward direction: compute D_k2(C) for all k2
    for k2 in range(256):
        intermediate = TinyCipher(k2).decrypt(ctxt)
        backward_map[intermediate].add(k2)

    # Find collisions in the middle
    candidates = []
    common_intermediates = forward_map.keys() & backward_map.keys()

    for intermediate in common_intermediates:
        for k1, k2 in product(forward_map[intermediate], backward_map[intermediate]):
            candidates.append((k1, k2))

    return candidates


def attack_4enc(ptxt: int, ctxt: int) -> List[Tuple[int, int, int, int]]:
    """
    Break quadruple encryption: C = E_k4(E_k3(E_k2(E_k1(M))))

    Meet in middle after 2 encryptions:
    - Forward: compute E_k2(E_k1(M))
    - Backward: compute D_k3(D_k4(C))

    Complexity: O(2^2n) instead of O(2^4n) brute force
    """
    forward_map = defaultdict(set)  # intermediate -> {(k1, k2)}
    backward_map = defaultdict(set)  # intermediate -> {(k3, k4)}

    # Forward: compute first two encryptions
    for k1 in range(256):
        first_enc = TinyCipher(k1).encrypt(ptxt)
        for k2 in range(256):
            intermediate = TinyCipher(k2).encrypt(first_enc)
            forward_map[intermediate].add((k1, k2))

    # Backward: compute last two decryptions
    for k4 in range(256):
        first_dec = TinyCipher(k4).decrypt(ctxt)
        for k3 in range(256):
            intermediate = TinyCipher(k3).decrypt(first_dec)
            backward_map[intermediate].add((k3, k4))

    # Find collisions
    candidates = []
    common_intermediates = forward_map.keys() & backward_map.keys()

    for intermediate in common_intermediates:
        for (k1, k2), (k3, k4) in product(
            forward_map[intermediate], backward_map[intermediate]
        ):
            candidates.append((k1, k2, k3, k4))

    return candidates


def demo(attack_name, test_case, attack_func):
    """Demonstrate MITM attack for the specified number of encryption layers."""
    # Generate test case
    original_keys, ptxt, ctxt = test_case

    # Perform attack
    recovered_keys = attack_func(ptxt, ctxt)

    # Verify all candidates
    for keys in recovered_keys:
        test_ciphertext = ptxt
        for key in keys:
            test_ciphertext = TinyCipher(key).encrypt(test_ciphertext)

        assert test_ciphertext == ctxt

    print(f"=== {attack_name} Meet-in-the-Middle Attack ===")
    print(f"Original keys: {' '.join(f'{k:02x}' for k in original_keys)}")
    print(f"Plaintext:     {ptxt:08x}")
    print(f"Ciphertext:    {ctxt:08x}")
    print()

    print(f"Recovered {len(recovered_keys)} valid key combination(s):")
    for keys in recovered_keys:
        print(f"  - {' '.join(f'{k:02x}' for k in keys)}")
    print()


if __name__ == "__main__":
    # Demonstrate double encryption attack
    demo(
        "Double Encryption",
        _generate_test_case(2),
        attack_2enc,
    )

    # Demonstrate quadruple encryption attack
    demo(
        "Quadruple Encryption",
        _generate_test_case(4),
        attack_4enc,
    )

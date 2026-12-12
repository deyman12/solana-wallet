"""Solana Wallet CLI."""
import argparse
import getpass
import hashlib
import os
import sys

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZ"       "abcdefghijkmnopqrstuvwxyz"


def _b58decode(text):
    value = 0
    for char in text:
        value = value * 58 + B58.index(char)
    raw = value.to_bytes((value.bit_length() + 7) // 8,
                         "big")
    pad = len(text) - len(text.lstrip("1"))
    return b"\x00" * pad + raw

from solana_wallet.wallet import (find_program_address,
                                  find_solana_path,
                                  keypair_from_seed32,
                                  solana_path_variants)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="solana-wallet")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("keygen")
    sub.add_parser("variants",
                   help="addresses a mnemonic restores to")
    f = sub.add_parser("find",
                       help="which path gives an address")
    f.add_argument("address")
    p = sub.add_parser("pda")
    p.add_argument("--program", required=True,
                   help="program id, base58")
    p.add_argument("--seeds", nargs="*", default=[],
                   help="seed strings")
    args = parser.parse_args(argv)
    if args.cmd == "keygen":
        pair = keypair_from_seed32(os.urandom(32))
        print(f"address: {pair['address']}")
        print(f"secret (base58): {pair['secret_base58']}")
        print(f"secret (json):   "
              f"{pair['secret_json_array']}")
        print("the secret is the wallet: back it up "
              "offline", file=sys.stderr)
        return 0
    if args.cmd == "pda":
        try:
            program_id = _b58decode(args.program)
            seeds = [s.encode() for s in args.seeds]
            address, bump = find_program_address(
                seeds, program_id)
        except Exception as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(f"pda:  {address}")
        print(f"bump: {bump}")
        return 0
    phrase = getpass.getpass("Mnemonic (hidden): ")
    if args.cmd == "variants":
        for label, address in solana_path_variants(
                phrase.strip()).items():
            print(f"{label:32} {address}")
        return 0
    label = find_solana_path(phrase.strip(), args.address)
    if label:
        print(f"found via: {label}")
        return 0
    print("no known path derives that address",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

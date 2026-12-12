import sys
sys.path.insert(0, "src")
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

PHRASE = ("abandon abandon abandon abandon abandon "
          "abandon abandon abandon abandon abandon "
          "abandon about")


def test_variants_and_find():
    variants = solana_path_variants(PHRASE)
    assert len(variants) >= 3
    label, address = next(iter(variants.items()))
    assert find_solana_path(PHRASE, address) == label


def test_keypair_and_pda():
    pair = keypair_from_seed32(bytes(32))
    assert len(_b58decode(pair["address"])) == 32
    program = _b58decode(
        "11111111111111111111111111111111")
    address, bump = find_program_address(
        [b"vault"], program)
    assert 0 <= bump <= 255
    assert len(_b58decode(address)) == 32


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)

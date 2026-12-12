# Solana Wallet

Solana offline tools: generate a keypair in every common encoding, see every address a mnemonic restores to across wallet derivation conventions, find which path produced an address, and derive program addresses (PDAs).

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/solana-wallet.git
```

## Usage

```bash
solana-wallet keygen
solana-wallet variants
solana-wallet find <address>
solana-wallet pda --program <program-id> --seeds vault user1
```

## Notes

- The same mnemonic restores to different Solana addresses in different wallets; `variants` shows them all instead of guessing.
- A PDA is deliberately off the ed25519 curve, so no private key exists for it; only the program can sign for it.

## License

MIT

# Nyamagia cartridge 0.6.1

Profile: `seed`. This is a reviewable raw cartridge, not an adopted workspace and not an installable bundle.

- `manifest.json` records active definition nodes and separate `support_files` with hashes.
- `tree/` contains the manifested bytes at repository-relative paths.
- `SCRUB-LEDGER.md` records the profile-specific exclusions, substitutions and review flags.
- `LICENSE`, `NOTICE.md` and `WHATS-NEW.md` carry attribution and release context when present.

A raw cartridge intentionally has no installer. A host may wrap it in a separately versioned installable bundle with plan/install/revert behavior. Receiving or copying either layer does not adopt the offered identity; reception remains an explicit local decision.

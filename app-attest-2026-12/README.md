# Data and method: Could Macs and iPhones with App Attest be the next permissionless TEE platform?

Post: [safehivemind.com/posts/app-attest-devproof](https://safehivemind.com/posts/app-attest-devproof), published 17 December 2026. Everything here comes from public sources and was gathered from 16 to 17 December 2026. `SOURCES.md` lists every outside claim in the post with its original link and an archived copy; `sources.json` holds the same entries, with the exact quoted strings, for automated checking.

## Checking the sources (`check.py`)

`python3 check.py` fetches every URL in `sources.json`, checks each quoted string against the fetched text and writes `SOURCES.md`. GitHub links pinned to a commit are read from raw.githubusercontent.com at that commit, Apple documentation pages from Apple's JSON documentation API, and other pages as HTML with tags stripped. Before comparing, both sides drop `*`, backticks and backslashes, straighten curly quotes and collapse whitespace. `python3 check.py --archive` also asks the Wayback Machine to save each URL that has no archived copy yet and records the snapshot URL or the error. The script that built the earlier kits is not in this repository, so this one was written for this kit.

sepolia.basescan.org refuses automated fetches; the gas figures rest on the receipts in `onchain/` instead.

## Darkbloom statements

The dates and commits of Darkbloom's statements come from the git history of [Layr-Labs/d-inference](https://github.com/Layr-Labs/d-inference), read from a clone at commit `57df1f8f` (15 December 2026). Each statement the post quotes is checked against the file at the commit cited in `SOURCES.md`. The coordinator and console source left the public repository on 13 October 2026 (commit `1303626b`); the post's links to that code are pinned to `82968020` (6 October), a public version from before the move. 19 commits touched `coordinator/` or `console-ui/` between it and the move.

`darkbloom/providers-attestation-2026-12-16.json` is Darkbloom's public provider list, `GET https://api.darkbloom.dev/v1/providers/attestation`, captured on 16 December 2026. It lists 1,023 providers, 955 of them with `app_attest_authorized: true`. Each record holds verdicts and posture flags (`app_attest_authorized`, `sip_enabled`, `secure_boot_enabled` and so on) and the Secure Enclave public key; its `verification` object holds only `observed_at`, `app_attest.state`, `app_attest.verified_at`, `app_attest.expires_at` and `legacy.state`. No record holds a certificate chain, an assertion or a CDHash.

## On-chain record (`onchain/`)

One `cast receipt --json` file per transaction, fetched from `https://sepolia.base.org`. `./receipts.sh` refetches them and prints the gas used:

| Transaction | What | Gas | Block |
|---|---|---|---|
| `0x7f392a52…` | `enrollLeafProof`, Mac mini, issue #4 | 4,507,317 | 72665778 |
| `0x8b434646…` | `checkIn` without an address, issue #4 | 256,062 | 72665789 |
| `0x56e06c3d…` | `checkIn` with the mint, issue #5 | 323,105 | 72666142 |
| `0xdb244ca1…` | `enroll` checked in Solidity, earlier deployment, issue #2 | 14,520,888 | 72645751 |
| `0x80e43175…` | `checkIn`, earlier deployment, issue #2 | 256,533 | 72645756 |

All five have status 1. The issue #5 receipt includes a `Transfer` event from the zero address, which is the token mint.

## Our own repository

Statements about the check-in app, the registry rule, the circuit and the tools point to [safehivemind/app-attest-onchain](https://github.com/safehivemind/app-attest-onchain) at commit `87077744` (16 December 2026), and to `fab997a2` (17 December) for the registry, the check-in contract and the token minted from issue #9.

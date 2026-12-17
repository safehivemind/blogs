#!/bin/sh
# Refetch each receipt from Base Sepolia and print its gas used.
set -e
cd "$(dirname "$0")"
for f in 0x*.json; do
  t=${f%.json}
  cast receipt --json --rpc-url https://sepolia.base.org "$t" > "$f"
  echo "$t $(cast to-dec "$(jq -r .gasUsed "$f")") block $(cast to-dec "$(jq -r .blockNumber "$f")")"
done

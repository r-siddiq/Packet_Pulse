#!/usr/bin/env bash
set -euo pipefail
# Build images
docker compose build
echo "Usage:"
echo "  ./run.sh pinger   # start server_pinger and run client_pinger (attached)"
echo "  ./run.sh hb       # start server_hb and run client_hb (attached)"
choice="${1:-pinger}"
if [[ "$choice" == "hb" ]]; then
  docker compose up -d server_hb
  docker compose run --rm client_hb
else
  docker compose up -d server_pinger
  docker compose run --rm client_pinger
fi

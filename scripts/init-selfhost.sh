#!/usr/bin/env bash
set -euo pipefail

if [ -f .env ]; then
  echo ".env already exists. Refusing to overwrite."
  exit 1
fi

cp .env.selfhost.example .env
SECRET=$(openssl rand -hex 32 2>/dev/null || python3 -c "import secrets; print(secrets.token_hex(32))")
sed -i.bak "s/replace-with-32-byte-random-hex/${SECRET}/" .env && rm -f .env.bak
echo "Initialized .env with a fresh random SECRET_KEY. Edit domain & email settings before starting."

#!/usr/bin/env bash

cd "$(dirname "$0")" || exit 1

for f in db/0*.sql; do
  echo "Running $f"
  sudo mariadb <"$f" || exit 1
done

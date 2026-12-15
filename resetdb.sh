#!/usr/bin/env bash
# Drops and rebuilds the worship_team database from db/, with sample data.
cd "$(dirname "$0")" || exit 1

for f in db/0*.sql; do
  echo "Running $f"
  sudo mariadb < "$f" || exit 1
done

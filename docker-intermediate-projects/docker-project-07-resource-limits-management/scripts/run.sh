#!/bin/bash
set -Eeuo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"

echo "Starting resource monitoring application..."

docker compose up -d resource-monitor

echo "Application started."
echo "Application URL: http://localhost:5000"
echo "Health URL: http://localhost:5000/health"

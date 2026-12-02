#!/bin/bash
set -Eeuo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"

echo "Building Docker resource monitoring application..."

docker compose build resource-monitor

echo "Docker image build completed successfully."

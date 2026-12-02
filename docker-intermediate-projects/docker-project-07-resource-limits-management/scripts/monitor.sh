#!/bin/bash
set -Eeuo pipefail

CONTAINER_NAME="project07-resource-monitor"

if ! docker container inspect "$CONTAINER_NAME" >/dev/null 2>&1; then
    echo "Error: Container $CONTAINER_NAME does not exist."
    exit 1
fi

echo "Monitoring Docker container resources..."
docker stats "$CONTAINER_NAME"

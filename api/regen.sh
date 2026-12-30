#!/bin/bash
set -eu

PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_ROOT"

# Run the generator and its formatter in the same environment.
if ! command -v openapi-python-client >/dev/null && [ -x .venv/bin/python ]; then
    export PATH="$PROJECT_ROOT/.venv/bin:$PATH"
fi

python scripts/generate_clients.py
python scripts/generate_init_stub.py

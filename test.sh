#!/bin/bash
set -o allexport
source .env.dev
uv run pytest
set +o allexport

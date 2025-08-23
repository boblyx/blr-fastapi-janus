set -o allexport
source .env.dev
uv run src/main.py
set +o allexport

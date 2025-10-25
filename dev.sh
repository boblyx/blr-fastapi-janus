set -o allexport
source .env
uv run src/main.py
set +o allexport

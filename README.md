# Fast API Boilerplate
- This repo contains boilerplate setup for FastAPI applications.
- Describe solution here

## Development
1. Install `uv` for package management
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
1. Install all dependencies
    ```bash
    uv sync
    ```
1. Save `sample.env` to `.env.dev` and edit accordingly for environment variables. Convenience script init-env.sh helps with this.
    ```bash
    bash init-env.sh
    ```
1. To start the dev server:
    ```bash
    bash dev.sh
    ```

## Production
1. Build the docker container
    ```bash
    docker compose build
    ```
2. Run the container
    ```bash
    docker compose up -d
    ```

## Stack
- List stack components here

## Contributors
- Bob YX Lee

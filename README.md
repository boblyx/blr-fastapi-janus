# Fast API + JanusGraph Boilerplate
This repo contains boilerplate setup for FastAPI applications using [JanusGraph](https://github.com/janusgraph/janusgraph)

## Development
1. Start a local Apache Cassandra and JanusGraph containers
    ```bash
    docker compose up -d db cassandra
    ```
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
|Technology| Purpose|
|---|---|
|FastAPI|API Framework|
|JanusGraph|GraphDB|
|Apache Cassandra|Storage backend|

## Contributors
- Bob YX Lee

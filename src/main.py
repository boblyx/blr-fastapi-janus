"""
api.py

"""

__author__ = "Your Name"

import os
import sys
import json
import time
import logging
from uuid import uuid4
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, HTTPException, status, Response, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder

import uvicorn

from apps.sub_app import sub_app
from utils.janus.gremlin_client import GremlinClient
from gremlin_python.driver.protocol import GremlinServerError

logger = logging.getLogger("uvicorn.error")
logger.setLevel(logging.DEBUG)

has_template_config = False

@asynccontextmanager
async def lifespan(app: FastAPI):
    global has_template_config
    logger.debug("Running on http://%s:%s" % (host, str(port)))
    has_template_config = False
    persist_obj = {
        "obj": "This is my stateful object that can be referenced across all routes & sub-apps"
    }
    yield {"persist_obj": persist_obj}
    persist_obj.clear()
    return


env = os.environ
TITLE = "Sample API"
APP_DESC = f"""## Sub Apps:
- [{env["BASE_PATH"]}]({env["BASE_PATH"]}/docs): Main API docs
- [{env["SUB_PATH"]}]({env["SUB_PATH"]}/docs): Sub API docs
"""
app = FastAPI(title=TITLE, description=APP_DESC, lifespan=lifespan)
subapp = FastAPI()

host = env["API_HOST"]
port = int(env["API_PORT"])
main_app = FastAPI(root_path=env["BASE_PATH"])

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@main_app.get("/")
def root(request: Request):
    """Returns health of the server."""
    global has_template_config
    client = GremlinClient()
    client.health()
    res = None
    try:
        res = client.template_config()
    except GremlinServerError as e:
        #if e.status_code == 597:
        #    has_template_config = True
        pass
    #if not has_template_config:
    #    try:
    #        res = client.template_config()
    #    except GremlinServerError as e:
    #        if e.status_code == 597:
    #            has_template_config = True
    #        pass
    client.close()
    return request.state.persist_obj

@main_app.post("/api/v1/graph")
def graph(name: str):
    """
    Creates or opens graph with given name

    """
    client = GremlinClient()
    res = client.open_graph(name)
    # TODO: don't use user supplied name to create graph
    # Keep a store of ids
    client.close()
    return {"msg": f"Graph {name} was opened."}

@main_app.post("/api/v1/graph/{graph_id}/node")
def node(graph_id, label: str, props: dict):
    """
    Creates a node

    """
    client = GremlinClient()
    node_id = client.add_node(graph_id, label, props)
    return {"node_id": node_id}

@main_app.get("/api/v1/graph/{graph_id}/node/{node_id}")
def node(graph_id, node_id):
    """
    Creates a node

    """
    client = GremlinClient()
    res = client.node_from_id(graph_id, node_id)
    return res

@main_app.post("/api/v1/graph/{graph_id}/edge")
def edge(graph_id, label: str, source_id: str, target_id:str, props: dict):
    """
    Creates an edge

    """
    
    pass

@main_app.get("/api/v1/graph/{graph_id}/edge/{edge_id}")
def node(graph_id, edge_id):
    """
    Creates a node

    """
    client = GremlinClient()
    #res = client.node_from_id(graph_id, edge_id)
    return res

@main_app.post("/api/v1/graph/{graph_id}/subgraph")
def subgraph(graph_id, nodes:dict, edges:dict):
    """UNIMPLEMENTED

    """

    pass
    
app.mount(env["SUB_PATH"], sub_app)
app.mount(env["BASE_PATH"], main_app)

if __name__ == "__main__":
    uvicorn.run("main:app", host=host, port=port, log_level="info", reload=True)
    logging.info("Running on http://%s:%s" % (host, str(port)))

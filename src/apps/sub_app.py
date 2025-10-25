"""
subapp.py

Sub app to be mounted on main FastAPI app.
"""

import os
import sys

from fastapi import FastAPI, Request, HTTPException, status, Response, APIRouter
from fastapi.encoders import jsonable_encoder

env = os.environ
sub_app = FastAPI(root_path=env["SUB_PATH"])


@sub_app.get("/")
def test(request: Request):
    """Returns health of subapp."""
    # Returns stateful object from parent app
    return request.state.persist_obj


@sub_app.post("/add")
def add(obj: str):
    return obj

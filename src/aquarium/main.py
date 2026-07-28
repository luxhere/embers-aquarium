from __future__ import annotations

import os
from pathlib import Path

import uvicorn

from .api import create_app
from .store import JsonStore

DATA_PATH = Path(os.getenv("AQUARIUM_DATA", "data/aquarium.json"))
app = create_app(
    store=JsonStore(DATA_PATH),
    tick_interval=float(os.getenv("AQUARIUM_TICK_SECONDS", "2")),
)


def run() -> None:
    uvicorn.run(
        "aquarium.main:app",
        host=os.getenv("AQUARIUM_HOST", "127.0.0.1"),
        port=int(os.getenv("AQUARIUM_PORT", "8765")),
        reload=False,
    )

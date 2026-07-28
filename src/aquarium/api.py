from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse

from .models import AdvanceRequest, Fish, FishCreate, Frame, Tank, TankCreate
from .store import MemoryStore


def create_app(store: MemoryStore | None = None) -> FastAPI:
    aquarium = store or MemoryStore()
    app = FastAPI(title="Ember's Aquarium", version="0.1.0")
    index = Path(__file__).with_name("static") / "index.html"

    @app.get("/", include_in_schema=False)
    def home() -> FileResponse:
        return FileResponse(index)

    def require_tank(tank_id: str) -> Tank:
        tank = aquarium.get_tank(tank_id)
        if tank is None:
            raise HTTPException(status_code=404, detail="Tank not found")
        return tank

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "alive", "name": "Ember's Aquarium"}

    @app.post("/api/tanks", response_model=Tank, status_code=status.HTTP_201_CREATED)
    def create_tank(data: TankCreate) -> Tank:
        return aquarium.create_tank(data)

    @app.get("/api/tanks", response_model=list[Tank])
    def list_tanks() -> list[Tank]:
        return aquarium.list_tanks()

    @app.get("/api/tanks/{tank_id}", response_model=Tank)
    def get_tank(tank_id: str) -> Tank:
        return require_tank(tank_id)

    @app.post("/api/tanks/{tank_id}/fish", response_model=Fish, status_code=status.HTTP_201_CREATED)
    def add_fish(tank_id: str, data: FishCreate) -> Fish:
        require_tank(tank_id)
        return aquarium.add_fish(tank_id, data)

    @app.get("/api/tanks/{tank_id}/fish", response_model=list[Fish])
    def list_fish(tank_id: str) -> list[Fish]:
        require_tank(tank_id)
        return aquarium.list_fish(tank_id)

    @app.post("/api/tanks/{tank_id}/advance", response_model=Frame)
    def advance(tank_id: str, data: AdvanceRequest) -> Frame:
        require_tank(tank_id)
        return aquarium.advance(tank_id, data.steps)

    @app.get("/api/tanks/{tank_id}/frames/latest", response_model=Frame)
    def latest_frame(tank_id: str) -> Frame:
        require_tank(tank_id)
        return aquarium.latest_frame(tank_id)

    return app

from __future__ import annotations

import json
import random
from pathlib import Path
from uuid import uuid4

from .models import Fish, FishCreate, FishFrame, Frame, Tank, TankCreate


class MemoryStore:
    def __init__(self) -> None:
        self.tanks: dict[str, Tank] = {}
        self.fish: dict[str, list[Fish]] = {}
        self.frames: dict[str, Frame] = {}

    def create_tank(self, data: TankCreate) -> Tank:
        tank = Tank(id=str(uuid4()), **data.model_dump())
        self.tanks[tank.id] = tank
        self.fish[tank.id] = []
        self.frames[tank.id] = self._frame(tank)
        self._changed()
        return tank

    def get_tank(self, tank_id: str) -> Tank | None:
        return self.tanks.get(tank_id)

    def list_tanks(self) -> list[Tank]:
        return list(self.tanks.values())

    def add_fish(self, tank_id: str, data: FishCreate) -> Fish:
        fish = Fish(id=str(uuid4()), **data.model_dump())
        self.fish[tank_id].append(fish)
        self.frames[tank_id] = self._frame(self.tanks[tank_id])
        self._changed()
        return fish

    def list_fish(self, tank_id: str) -> list[Fish]:
        return self.fish[tank_id]

    def advance(self, tank_id: str, steps: int) -> Frame:
        tank = self.tanks[tank_id]
        rng = random.Random(tank.seed + tank.tick)
        for inhabitant in self.fish[tank_id]:
            for _ in range(steps):
                inhabitant.x = min(1.0, max(0.0, inhabitant.x + rng.uniform(-0.06, 0.06)))
                inhabitant.y = min(1.0, max(0.0, inhabitant.y + rng.uniform(-0.04, 0.04)))
        tank.tick += steps
        self.frames[tank_id] = self._frame(tank)
        self._changed()
        return self.frames[tank_id]

    def latest_frame(self, tank_id: str) -> Frame:
        return self.frames[tank_id]

    def _frame(self, tank: Tank) -> Frame:
        return Frame(
            tank_id=tank.id,
            tick=tank.tick,
            water=tank.water,
            fish=[FishFrame(**fish.model_dump()) for fish in self.fish[tank.id] if fish.alive],
        )

    def _changed(self) -> None:
        pass


class JsonStore(MemoryStore):
    def __init__(self, path: str | Path | None) -> None:
        self.path = Path(path) if path is not None else None
        super().__init__()
        if self.path is not None and self.path.exists():
            self._load()

    @classmethod
    def memory(cls) -> "JsonStore":
        return cls(None)

    def _changed(self) -> None:
        if self.path is None:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "tanks": {key: value.model_dump(mode="json") for key, value in self.tanks.items()},
            "fish": {
                key: [value.model_dump(mode="json") for value in inhabitants]
                for key, inhabitants in self.fish.items()
            },
            "frames": {key: value.model_dump(mode="json") for key, value in self.frames.items()},
        }
        temporary = self.path.with_suffix(self.path.suffix + ".tmp")
        temporary.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        temporary.replace(self.path)

    def _load(self) -> None:
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        self.tanks = {key: Tank.model_validate(value) for key, value in payload["tanks"].items()}
        self.fish = {
            key: [Fish.model_validate(value) for value in inhabitants]
            for key, inhabitants in payload["fish"].items()
        }
        self.frames = {key: Frame.model_validate(value) for key, value in payload["frames"].items()}

from __future__ import annotations

from pydantic import BaseModel, Field


class Water(BaseModel):
    temperature_c: float = 25.0
    ph: float = 7.0
    oxygen: float = 0.85


class TankCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str = ""
    seed: int = 1


class Tank(TankCreate):
    id: str
    tick: int = 0
    water: Water = Field(default_factory=Water)


class FishCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    species: str = "ember tetra"
    color: str = "ember-orange"


class Fish(FishCreate):
    id: str
    alive: bool = True
    x: float = 0.5
    y: float = 0.5
    energy: float = 1.0


class AdvanceRequest(BaseModel):
    steps: int = Field(default=1, ge=1, le=10_000)


class FishFrame(BaseModel):
    id: str
    name: str
    color: str
    x: float
    y: float
    energy: float


class Frame(BaseModel):
    tank_id: str
    tick: int
    water: Water
    fish: list[FishFrame]

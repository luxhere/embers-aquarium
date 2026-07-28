from __future__ import annotations

import hashlib

from pydantic import BaseModel, Field, model_validator


FISH_PALETTE = (
    "#d76545",  # copper red
    "#f2a65a",  # flame gold
    "#ef476f",  # coral rose
    "#8ecae6",  # clear blue
    "#b8a1e3",  # lavender
    "#78c6a3",  # river green
)

NAMED_COLORS = {
    "copper-red": "#d76545",
    "ember-orange": "#d76545",
}


def color_for_fish(name: str) -> str:
    if name.casefold() == "ember":
        return NAMED_COLORS["copper-red"]
    digest = hashlib.sha256(name.casefold().encode("utf-8")).digest()
    return FISH_PALETTE[digest[0] % len(FISH_PALETTE)]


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
    color: str | None = None

    @model_validator(mode="after")
    def choose_visible_color(self) -> "FishCreate":
        if self.color in NAMED_COLORS:
            self.color = NAMED_COLORS[self.color]
        elif self.color is None:
            self.color = color_for_fish(self.name)
        return self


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

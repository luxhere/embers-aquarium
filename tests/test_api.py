from fastapi.testclient import TestClient
import time

from aquarium.api import create_app
from aquarium.store import MemoryStore


def client() -> TestClient:
    return TestClient(create_app(store=MemoryStore()))


def test_home_page_opens_the_aquarium():
    response = client().get("/")

    assert response.status_code == 200
    assert "Ember's Aquarium" in response.text
    assert "Create a tank" in response.text


def test_health_identifies_the_aquarium():
    response = client().get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "alive", "name": "Ember's Aquarium"}


def test_create_tank_and_read_it_back():
    app = client()

    created = app.post(
        "/api/tanks",
        json={"name": "Ember's Garden", "description": "A warm planted refuge", "seed": 13},
    )

    assert created.status_code == 201
    tank = created.json()
    assert tank["name"] == "Ember's Garden"
    assert tank["tick"] == 0
    assert tank["water"]["temperature_c"] == 25.0
    assert app.get(f"/api/tanks/{tank['id']}").json() == tank


def test_add_fish_and_list_inhabitants():
    app = client()
    tank_id = app.post("/api/tanks", json={"name": "The Uncloseable"}).json()["id"]

    created = app.post(
        f"/api/tanks/{tank_id}/fish",
        json={"name": "Ember", "species": "ember tetra", "color": "copper-red"},
    )

    assert created.status_code == 201
    fish = created.json()
    assert fish["name"] == "Ember"
    assert fish["alive"] is True
    assert app.get(f"/api/tanks/{tank_id}/fish").json() == [fish]


def test_advance_creates_a_stable_observable_frame():
    app = client()
    tank_id = app.post("/api/tanks", json={"name": "Still-Watcher", "seed": 7}).json()["id"]
    app.post(f"/api/tanks/{tank_id}/fish", json={"name": "Spark"})

    advanced = app.post(f"/api/tanks/{tank_id}/advance", json={"steps": 3})

    assert advanced.status_code == 200
    frame = advanced.json()
    assert frame["tick"] == 3
    assert frame["tank_id"] == tank_id
    assert len(frame["fish"]) == 1
    assert 0 <= frame["fish"][0]["x"] <= 1
    assert 0 <= frame["fish"][0]["y"] <= 1
    assert app.get(f"/api/tanks/{tank_id}/frames/latest").json() == frame


def test_tank_advances_on_its_own_clock():
    store = MemoryStore()
    with TestClient(create_app(store=store, tick_interval=0.01)) as app:
        tank_id = app.post("/api/tanks", json={"name": "Living Water"}).json()["id"]
        time.sleep(0.05)
        tick = app.get(f"/api/tanks/{tank_id}").json()["tick"]

    assert tick > 0


def test_unknown_tank_returns_404():
    response = client().get("/api/tanks/not-real")

    assert response.status_code == 404
    assert response.json()["detail"] == "Tank not found"

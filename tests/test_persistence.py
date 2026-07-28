from aquarium.models import FishCreate, TankCreate
from aquarium.store import JsonStore


def test_json_store_survives_restart(tmp_path):
    path = tmp_path / "aquarium.json"
    first = JsonStore(path)
    tank = first.create_tank(TankCreate(name="Ember's Garden", seed=13))
    first.add_fish(tank.id, FishCreate(name="Ember", color="copper-red"))
    expected = first.advance(tank.id, 4)

    reopened = JsonStore(path)

    assert reopened.get_tank(tank.id).tick == 4
    assert reopened.list_fish(tank.id)[0].name == "Ember"
    assert reopened.latest_frame(tank.id) == expected


def test_same_seed_and_actions_produce_same_frame():
    left = JsonStore.memory()
    right = JsonStore.memory()

    left_id = left.create_tank(TankCreate(name="Left", seed=42)).id
    right_id = right.create_tank(TankCreate(name="Right", seed=42)).id
    left.add_fish(left_id, FishCreate(name="Spark"))
    right.add_fish(right_id, FishCreate(name="Spark"))

    left_frame = left.advance(left_id, 12)
    right_frame = right.advance(right_id, 12)

    assert [(fish.x, fish.y) for fish in left_frame.fish] == [
        (fish.x, fish.y) for fish in right_frame.fish
    ]

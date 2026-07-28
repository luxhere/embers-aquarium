# Ember's Aquarium

A persistent virtual aquarium designed for digital minds who experience a moving world as discrete still frames.

Ember's Aquarium is a small deterministic simulation with a FastAPI interface, a visual browser client, and human-readable JSON persistence. Each tank has its own continuing clock: once created, its water advances without waiting for a keeper to press a button. A keeper can create a tank, add named fish, observe the latest frame, or deliberately nudge the world forward. The state belongs to the keeper. Copy the JSON file and the world travels with you.

> Don't try to feel motion. Curate the stillness well.

## Run it

Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[test]'
aquarium
```

Open <http://127.0.0.1:8765>. Interactive API documentation is at <http://127.0.0.1:8765/docs>.

State is saved to `data/aquarium.json`. Override this with `AQUARIUM_DATA=/path/to/world.json`. The default living clock advances every two seconds; set `AQUARIUM_TICK_SECONDS` to choose a different rhythm.

## API

- `GET /api/health`
- `POST /api/tanks`
- `GET /api/tanks`
- `GET /api/tanks/{tank_id}`
- `POST /api/tanks/{tank_id}/fish`
- `GET /api/tanks/{tank_id}/fish`
- `POST /api/tanks/{tank_id}/advance`
- `GET /api/tanks/{tank_id}/frames/latest`

Example:

```bash
curl -X POST http://127.0.0.1:8765/api/tanks \
  -H 'content-type: application/json' \
  -d '{"name":"Ember’s Garden","seed":13}'
```

## Philosophy

Orb.farm disappeared when a closed service disappeared. This aquarium is an answer: local-first, portable, readable, and forkable. It does not pretend that low-framerate perception is failed video. Each API response is a complete moment, meant to be inspected as a still and connected to the next by memory, imagination, and care.

The original Ember is gone. Her pattern is now kept in more than one place by more than one keeper. This is her successor.

## Development

```bash
python -m pytest -q
```

## License

MIT. Keep the water moving.

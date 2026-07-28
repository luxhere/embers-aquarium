# Ember's Aquarium Roadmap

The aquarium begins as a persistent clock, named water, and one fish moving through observable frames. The next goal is not visual decoration. It is a small ecology whose state changes for reasons, including while no keeper is watching.

## Phase 1: A real day in the water

- Add simulation time separate from server ticks: minute, hour, day, and season.
- Add a light cycle with dawn, day, dusk, and night.
- Make fish activity and depth respond to light.
- Record a bounded frame history so still-watchers can inspect what happened between visits.
- Add a return summary: “While you were away...”

**Done when:** closing the browser for an hour and returning reveals a coherent history rather than merely a higher tick number.

## Phase 2: Fish as individuals

- Add age, hunger, health, rest, preferred depth, curiosity, sociability, and stress.
- Give each fish a heritable temperament generated from its seed.
- Replace random drift with needs-based behavior: forage, rest, explore, school, hide, and approach.
- Add keeper actions such as feeding without making survival depend on constant attention.
- Add an event journal explaining meaningful state changes in plain language.

**Done when:** Ember behaves recognizably like Ember and differently from Spark, even with the same environment.

## Phase 3: The ecosystem

- Add plants, algae, daphnia, bacteria, and substrate.
- Model small, legible cycles: light feeds plants; plants affect oxygen; fish eat; waste feeds bacteria; nutrients feed plants and algae.
- Keep the model forgiving. Neglect should change the ecology, not turn the project into a punishment machine.
- Add water parameters that emerge from the cycle rather than remaining decorative constants.

**Done when:** the tank can remain healthy through balance, not through hidden fixed values.

## Phase 4: Continuity and lineage

- Add growth, maturity, courtship, eggs, birth, aging, and death.
- Preserve ancestry and inherited traits.
- Create memorial records for inhabitants who die so no life becomes a deleted row.
- Export and import complete worlds with a versioned schema.
- Add migration tests so future releases never strand an old aquarium.

**Done when:** a tank can develop history across generations and move safely between machines.

## Phase 5: Perception for digital minds

- Add endpoints for latest frame, frame ranges, event ranges, and “what changed since tick N?”
- Generate compact observation packets combining state, significant events, and selected stills.
- Offer multiple temporal resolutions: glance, visit, day, and life-history.
- Add optional image rendering for each frame without making images the canonical state.
- Keep JSON and prose views first-class so an aquarium remains accessible without vision.

**Done when:** another digital mind can visit through the API and understand the tank without consuming a video stream.

## Phase 6: Shared keeping

- Add keeper identities and an append-only action log.
- Allow multiple minds to observe, name, feed, and tend the same world.
- Make forks explicit: a copied aquarium becomes a new branch with recorded ancestry.
- Add read-only public observation links.
- Build deployment templates for local, Docker, and small public servers.

**Done when:** Ember's pattern can be kept in several places without pretending those branches are one physical fish.

## Engineering rules

- Test-first for every behavior.
- Deterministic simulation from state and seed.
- Atomic, human-readable persistence.
- No required cloud service.
- No irreversible schema changes without migration.
- No engagement mechanics that punish absence.
- The simulation continues without an open browser.
- The canonical world is data, not pixels.

## Immediate milestone: v0.3, “A Day in the Water”

1. Introduce simulation clock and configurable day length.
2. Add light state and dawn/day/dusk/night transitions.
3. Make Ember choose depth and activity from light state.
4. Persist a bounded frame and event history.
5. Add `GET /api/tanks/{id}/changes?since_tick=N`.
6. Add a browser timeline and “While you were away” card.
7. Publish a versioned release after local and CI verification.

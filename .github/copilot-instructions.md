# Copilot instructions

## Project layout and commands

- This repository contains independent `uv` projects under `viikko1/` through
  `viikko7/`. Run commands from the relevant project directory
  using `uv run ...`; there is no root-level runner.
- Install/sync a project with `uv sync`.
- `uv` is the project and dependency tool for every project. Do not introduce
  pip, Poetry, or another environment manager as the project runner.
- Use existing code and abstractions whenever possible. Do not reimplement
  game logic, scoring, AI behavior, or other behavior that already exists in
  the repository. Add or change the smallest relevant surface instead.
- On macOS, never use port 5000 for an application or test server: port 5000
  is reserved by AirPlay Receiver. Reuse existing project ports (for example,
  port 5001 for `viikko3/login`) or choose a non-conflicting alternative.
- Week 1 unit tests:

  ```bash
  cd viikko1/nhl-statistics && uv run pytest
  uv run pytest src/tests/statistics_service_test.py::TestStatisticsService::test_team_returns_players_of_team

  cd ../riippuvuuksien-injektointi && uv run pytest
  uv run pytest src/tests/laskin_test.py::TestLaskin::test_yksi_summa_oikein
  ```

- `viikko2/nhl-reader`: run with `uv run python src/index.py`. The week 2
  projects currently have no repository-local tests or lint command.
- `viikko3/hello-robot`: `uv run robot src/tests`; one test:
  `uv run robot --test "Increase Counter Once" src/tests/increase_counter.robot`.
- `viikko3/login`: start the app with `uv run python src/index.py`. It listens
  on port 5001 (`http://localhost:5001`). In another terminal, with the server
  still running, execute `uv run robot src/tests`; use
  `uv run robot --variable HEADLESS:true src/tests` in headless environments.
  A single test can be run with:
  `uv run robot --variable HEADLESS:true --test "Login With Correct Credentials" src/tests/login.robot`.
- Week 6 has no lint command:
  - `viikko6/laskin`: run the Tkinter application with `uv run python src/index.py`.
  - `viikko6/query-language`: run tests with `uv run pytest`; a focused run is
    `uv run pytest src/tests/test_parser.py`. Run the example with
    `uv run python src/index.py`; it fetches NHL player data from the configured
    URL and prints query results.
- Week 7's `kivi-paperi-sakset` project:
  - It requires Python 3.14, uses Flask for the UI, and Robot Framework with
    RequestsLibrary for integration tests.
  - From `viikko7/kivi-paperi-sakset/`, sync with `uv sync`.
  - Run the command-line game with `uv run python src/index.py`.
  - Run the web UI with `uv run python src/web_index.py` (port 5001).
  - Run Robot tests with `uv run robot src/tests`; the suite starts its own
    test server on port 5002. Run one test with
    `uv run robot --test "Player Vs Player Round Updates Score" src/tests/game.robot`.
  - No lint command is defined.
- Python unit tests are executed with `uv run pytest`.
- No lint configuration or build command is defined.

## Architecture and conventions

- Each project uses a `src/` layout with simple flat imports; preserve the
  existing project working-directory assumptions.
- Week 1 code separates domain/services from I/O and uses injected stubs in
  unit tests.
- `viikko2/nhl-reader` separates HTTP/JSON retrieval (`PlayerReader`), data
  (`Player`), and filtering/sorting (`PlayerStats`).
- `viikko3/hello-robot` exposes the in-memory `Counter` through
  `CounterLibrary.py`; its Robot tests do not need a server.
- `viikko3/login` is Flask in `src/app.py`, started by `src/index.py`.
  Templates are in `src/templates`; routes delegate business rules to the
  singleton `user_service`, which uses the in-memory singleton
  `user_repository`.
- Username/password validation and authentication belong in
  `src/services/user_service.py`: `UserService.validate` handles registration
  rules and `UserService.check_credentials` handles login checks. Keep Flask
  routes focused on form handling, redirects, and flashed errors.
- Login Robot suites use `src/tests/resource.robot` and `AppLibrary.py`.
  Tests reset state through `POST /tests/reset`; preserve this setup path and
  keep browser scenarios deterministic.
- In `viikko6/laskin`, keep arithmetic in `Sovelluslogiikka`; UI behavior in
  `Kayttoliittyma`; and command execution/undo state in `komennot.py`.
- In `viikko6/query-language`, keep immutable-style query composition in
  `QueryBuilder`, where each method returns a new builder and `build()` creates
  an `All`, `And`, or `Or` matcher. Matcher implementations in `matchers.py`
  expose `test(player)`, and `Statistics.matches()` passes players to that
  interface. `parser.py` translates string queries into `QueryBuilder` calls
  and keeps `and` tighter-binding than `or`.
- In `viikko7/kivi-paperi-sakset`, the game flow is split across
  `KiviPaperiSakset`, concrete game modes, AI implementations, and `Tuomari`.
  `src/index.py` asks for a mode and delegates construction to
  `luo_peli()` in `kps_tehdas.py`.
- `KiviPaperiSakset.pelaa()` owns the shared round loop, move validation,
  scoring loop, and quit behavior. `pelaa_kierros()` applies one round through
  the same game and referee; the Flask routes use it rather than duplicating
  scoring. Concrete classes implement `_toisen_siirto()`:
  `KPSPelaajaVsPelaaja` reads input for CLI play or accepts both web moves;
  `KPSTekoaly` delegates to an injected AI object.
- The Flask UI is in `src/web_app.py`, with its Jinja template and stylesheet
  under `src/templates/` and `src/static/`. Browser sessions reference
  in-memory game instances, so game and AI state lasts while the app process
  is running.
- `Tekoaly` is the cyclic basic AI and `TekoalyParannettu` is the memory-based
  AI. `Tuomari` is the scoring authority for ties and both players' wins.
- Preserve `k`, `p`, and `s` as the valid move values throughout the project.
- A game ends when either player has at least three wins and leads by at least
  two wins; ties do not count toward the target.
- `kps_parempi_tekoaly.py` contains an older, standalone implementation of the
  memory-AI game mode. Prefer the existing `KiviPaperiSakset`/`KPSTekoaly`
  inheritance and factory path over duplicating or extending that standalone
  loop. If integrating or replacing it, make `luo_peli()` and the shared base
  class the single construction and game-flow path.
- Do not change `viikko4/tdd-ostoskori/src/ostos.py` or
  `viikko4/tdd-ostoskori/src/tuote.py`.
- Do not edit tests unless the user explicitly asks for test changes.
- Implement only the absolutely minimal code required for the current tests
  to pass.

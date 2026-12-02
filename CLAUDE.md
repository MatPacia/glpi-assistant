# glpi-assistant

Osobisty asystent pracy dla GLPI: tworzy taski z notatek i commitów, generuje raporty tygodniowe, estymuje czas zadań.
Repozytorium publiczne (portfolio): bez danych prywatnych, bez tokenów, bez odwołań do muzeum.

## Stack
Python 3.12+, uv, FastAPI, Pydantic v2, httpx, pytest, ruff, mypy (strict), GitHub Actions.

## Zasady
- Typy wszędzie, mypy strict musi przechodzić.
- Zewnętrzne API (GLPI, LLM) tylko przez adaptery z interfejsem (typing.Protocol); w testach nagrane odpowiedzi, CI nie wydaje tokenów.
- Sekrety w `.env` (w .gitignore), przykład w `.env.example`.
- Komendy: `uv run pytest`, `uv run ruff check .`, `uv run mypy .`

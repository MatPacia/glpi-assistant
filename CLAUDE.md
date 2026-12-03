# glpi-assistant

Asystent pracy dla GLPI (zadania projektów i zgłoszeń): rano pokazuje plan dnia, na koniec dnia dopytuje o postęp i uzupełnia realne daty i czasy, wykrywa duplikaty, estymuje zadania na podstawie historii i układa plan na kolejne dni.
Każdy zapis do GLPI tylko po potwierdzeniu użytkownika. Planowanie i liczby liczy kod, LLM tylko wyjaśnia, pyta i rozumie tekst.
Nic na sztywno pod jedną instancję GLPI: URL, tokeny, ID, statusy z konfiguracji lub z API.
Repozytorium publiczne (portfolio): bez danych prywatnych, bez tokenów, bez odwołań do muzeum.

## Stack
Python 3.12+, uv, Typer (CLI), Pydantic v2, httpx, SQLite, pytest, ruff, mypy (strict), GitHub Actions.
Testowe GLPI: `docker compose up -d` (konfiguracja w `.env`, wzór w `.env.example`).
FastAPI dopiero przy interfejsie webowym; Postgres z pgvector dopiero przy wykrywaniu duplikatów.

## Zasady
- Typy wszędzie, mypy strict musi przechodzić.
- Zewnętrzne API (GLPI, LLM) tylko przez adaptery z interfejsem (typing.Protocol); w testach nagrane odpowiedzi, CI nie wydaje tokenów.
- Sekrety w `.env` (w .gitignore), przykład w `.env.example`.
- Komendy: `uv run pytest`, `uv run ruff check .`, `uv run mypy .`

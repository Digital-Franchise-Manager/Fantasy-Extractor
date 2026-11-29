# NRL Fantasy 3704 Extractor

Modular extraction pipeline (`collector` -> `parser` -> `normalizer`) for NRL Fantasy Draft league `3704`.

## Modes
- **Fixture mode (`mode="fixture"`):** Uses local sample data right now without waiting on off-season endpoints.
- **HTTP mode (`mode="http"`):** Targets `/nrl_draft/api/leagues/3704` with a session token.
  - `401` / `403` / custom `555` ("need authorization") raises `AuthExpiredError`.
  - `404` raises `ResourceArchivedError` for missing or off-season routes.

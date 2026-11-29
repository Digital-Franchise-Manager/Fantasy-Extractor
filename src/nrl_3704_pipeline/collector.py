from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any
import httpx

from .contracts import AuthExpiredError, RawDocument, ResourceArchivedError


SAMPLE_LEAGUE_3704_PAYLOAD: dict[str, Any] = {
    "league_id": "3704",
    "game_mode": "nrl_draft",
    "season": 2026,
    "players": {
        "101": {"name": "Nathan Cleary", "club": "PEN", "positions": ["HFB"]},
        "202": {"name": "Kalyn Ponga", "club": "NEW", "positions": ["FLB"]},
        "303": {"name": "Payne Haas", "club": "BRI", "positions": ["FRF"]},
    },
    "draft_picks": [
        {"overall": 1, "round": 1, "pick": 1, "team_id": "t1", "player_id": "101", "auto": False},
        {"overall": 2, "round": 1, "pick": 2, "team_id": "t2", "player_id": "202", "auto": True},
    ],
    "rosters": [
        {"team_id": "t1", "team_name": "Penrith Panthers", "player_id": "101", "slot": "HFB"},
        {"team_id": "t2", "team_name": "Newcastle Knights", "player_id": "202", "slot": "FLB"},
    ],
    "trades": [
        {
            "trade_id": "tr_1",
            "round": 6,
            "from_team": "t1",
            "to_team": "t2",
            "sent_player_id": "303",
            "received_player_id": "202",
        }
    ],
}


class NrlDraftCollector:
    def __init__(
        self,
        league_id: str = "3704",
        mode: str = "fixture",
        base_url: str = "https://fantasy.nrl.com/nrl_draft/api",
        token: str | None = None,
        fixture_path: Path | None = None,
    ):
        self.league_id = str(league_id)
        self.mode = mode
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.fixture_path = fixture_path

    def collect_league_bundle(self) -> RawDocument:
        if self.mode == "fixture":
            if self.fixture_path and self.fixture_path.exists():
                payload = json.loads(self.fixture_path.read_text(encoding="utf-8"))
            else:
                payload = SAMPLE_LEAGUE_3704_PAYLOAD
            return RawDocument(
                source="nrl_fantasy",
                doc_type="draft_league_bundle",
                entity_id=self.league_id,
                fetched_at=datetime.now(timezone.utc),
                status_code=200,
                payload=payload,
                meta={"mode": "fixture"},
            )

        if not self.token:
            raise AuthExpiredError("No session token provided for live HTTP collection")

        url = f"{self.base_url}/leagues/{self.league_id}"
        with httpx.Client(
            headers={
                "Authorization": f"Bearer {self.token}",
                "Accept": "application/json",
                "User-Agent": "Mozilla/5.0",
            },
            timeout=15.0,
        ) as client:
            resp = client.get(url)

        if resp.status_code in (401, 403, 555):
            raise AuthExpiredError(
                f"Authorization required ({resp.status_code}) on {url}: {resp.text[:120]}"
            )
        if resp.status_code == 404:
            raise ResourceArchivedError(f"Endpoint not found (404) on {url}")
        resp.raise_for_status()

        return RawDocument(
            source="nrl_fantasy",
            doc_type="draft_league_bundle",
            entity_id=self.league_id,
            fetched_at=datetime.now(timezone.utc),
            status_code=resp.status_code,
            payload=resp.json(),
            meta={"mode": "http", "url": url},
        )

from .contracts import NormalizedRecord, ParsedRecord


class NrlDraftNormalizer:
    def normalize(self, record: ParsedRecord) -> NormalizedRecord:
        raw = record.raw_data

        if record.record_type == "draft_pick":
            return NormalizedRecord(
                record_type="draft_pick",
                league_id=record.league_id,
                data={
                    "overall_pick": int(raw["overall"]),
                    "round": int(raw["round"]),
                    "pick_in_round": int(raw["pick"]),
                    "team_id": str(raw["team_id"]),
                    "player_id": str(raw["player_id"]),
                    "player_name": str(raw.get("player_name") or "Unknown"),
                    "club": str(raw.get("club") or ""),
                    "was_autopick": bool(raw.get("auto", False)),
                },
            )

        if record.record_type == "roster_slot":
            return NormalizedRecord(
                record_type="roster_slot",
                league_id=record.league_id,
                data={
                    "team_id": str(raw["team_id"]),
                    "team_name": str(raw.get("team_name") or ""),
                    "player_id": str(raw["player_id"]),
                    "player_name": str(raw.get("player_name") or "Unknown"),
                    "club": str(raw.get("club") or ""),
                    "slot": str(raw["slot"]).upper(),
                },
            )

        return NormalizedRecord(
            record_type="trade",
            league_id=record.league_id,
            data={
                "trade_id": str(raw["trade_id"]),
                "round": int(raw["round"]),
                "from_team_id": str(raw["from_team"]),
                "to_team_id": str(raw["to_team"]),
                "sent_player_id": str(raw["sent_player_id"]),
                "received_player_id": str(raw["received_player_id"]),
            },
        )

from .contracts import ParsedRecord, RawDocument


class NrlDraftParser:
    def parse(self, raw_doc: RawDocument) -> list[ParsedRecord]:
        payload = raw_doc.payload
        league_id = str(payload.get("league_id") or raw_doc.entity_id)
        players = payload.get("players", {})
        records: list[ParsedRecord] = []

        for pick in payload.get("draft_picks", []):
            player_info = players.get(str(pick.get("player_id")), {})
            records.append(
                ParsedRecord(
                    record_type="draft_pick",
                    league_id=league_id,
                    source_doc_type=raw_doc.doc_type,
                    raw_data={
                        **pick,
                        "player_name": player_info.get("name"),
                        "club": player_info.get("club"),
                    },
                )
            )

        for slot in payload.get("rosters", []):
            player_info = players.get(str(slot.get("player_id")), {})
            records.append(
                ParsedRecord(
                    record_type="roster_slot",
                    league_id=league_id,
                    source_doc_type=raw_doc.doc_type,
                    raw_data={
                        **slot,
                        "player_name": player_info.get("name"),
                        "club": player_info.get("club"),
                    },
                )
            )

        for trade in payload.get("trades", []):
            records.append(
                ParsedRecord(
                    record_type="trade",
                    league_id=league_id,
                    source_doc_type=raw_doc.doc_type,
                    raw_data=trade,
                )
            )

        return records

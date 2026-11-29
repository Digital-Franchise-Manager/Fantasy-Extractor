import json
from .collector import NrlDraftCollector
from .contracts import AuthExpiredError, ResourceArchivedError
from .normalizer import NrlDraftNormalizer
from .parser import NrlDraftParser


def main() -> None:
    collector = NrlDraftCollector(league_id="3704", mode="fixture")
    parser = NrlDraftParser()
    normalizer = NrlDraftNormalizer()

    try:
        raw_doc = collector.collect_league_bundle()
    except AuthExpiredError as exc:
        print(f"[AUTH ERROR] {exc}")
        return
    except ResourceArchivedError as exc:
        print(f"[OFF-SEASON / MISSING] {exc}")
        return

    parsed_records = parser.parse(raw_doc)
    normalized_records = [normalizer.normalize(rec) for rec in parsed_records]

    print(f"Collected {raw_doc.doc_type} for league {raw_doc.entity_id} (status={raw_doc.status_code})")
    print(f"Produced {len(normalized_records)} normalized records:\n")
    for item in normalized_records:
        print(json.dumps({"type": item.record_type, **item.data}))


if __name__ == "__main__":
    main()

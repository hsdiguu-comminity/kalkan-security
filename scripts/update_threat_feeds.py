import csv
import json
from pathlib import Path

import yaml

BASE_DIR = Path(__file__).resolve().parent.parent

FEEDS_FILE = BASE_DIR / "tool-engine" / "threat-intel" / "feeds.yaml"

FIXTURES_DIR = BASE_DIR / "tests" / "fixtures"

SAMPLE_CSV = FIXTURES_DIR / "sample_feed.csv"
SAMPLE_JSON = FIXTURES_DIR / "sample_feed.json"
SAMPLE_TXT = FIXTURES_DIR / "sample_feed.txt"
OUTPUT_FILE = BASE_DIR / "scan-output" / "sample_normalized_feeds.json"


def load_feeds():
    with FEEDS_FILE.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    return data["feeds"]


def read_csv(file_path):
    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def read_json(file_path):
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def read_txt(file_path):
    with file_path.open("r", encoding="utf-8") as file:
        return [
            line.strip()
            for line in file
            if line.strip()
        ]
def normalize_records(records, source):
    normalized = []

    for record in records:
        if isinstance(record, str):
            url = record.strip()
        else:
            url = record.get("url", "").strip()

        if url:
            normalized.append({
                "url": url,
                "source": source
            })

    return normalized

def deduplicate_records(records):
    unique = {}

    for record in records:
        url = record["url"]
        source = record["source"]

        if url not in unique:
            unique[url] = {
                "url": url,
                "sources": []
            }

        if source not in unique[url]["sources"]:
            unique[url]["sources"].append(source)

    return list(unique.values())

def save_records(records):
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)


def main():
    feeds = load_feeds()

    print(f"Toplam kaynak sayisi: {len(feeds)}")

    for feed in feeds:
        print(f"Kaynak: {feed['name']}")

    csv_records = read_csv(SAMPLE_CSV)
    json_records = read_json(SAMPLE_JSON)
    txt_records = read_txt(SAMPLE_TXT)

    print(f"\nCSV kayit sayisi: {len(csv_records)}")
    print(f"JSON kayit sayisi: {len(json_records)}")
    print(f"TXT kayit sayisi: {len(txt_records)}")

    total = len(csv_records) + len(json_records) + len(txt_records)

    print(f"Toplam ornek kayit sayisi: {total}")
    normalized_records = (
        normalize_records(csv_records, "TestCSV")
        + normalize_records(json_records, "TestJSON")
        + normalize_records(txt_records, "TestTXT")
    )

    print(f"\nNormalize edilen kayit: {len(normalized_records)}")

    unique_records = deduplicate_records(normalized_records)

    removed = len(normalized_records) - len(unique_records)

    print(f"Silinen tekrar sayisi: {removed}")
    print(f"Benzersiz kayit sayisi: {len(unique_records)}")

    for record in unique_records:
        print(record)

    save_records(unique_records)

    print(f"\nSonuclar kaydedildi: {OUTPUT_FILE}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(f"Islem basarisiz: {error}")
        raise SystemExit(1) from error
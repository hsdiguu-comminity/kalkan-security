import httpx
import pytest

from scripts.update_threat_feeds import (
    SAMPLE_CSV,
    SAMPLE_JSON,
    SAMPLE_TXT,
    deduplicate_records,
    normalize_records,
    read_csv,
    read_json,
    read_txt,
)


def test_read_csv():
    assert len(read_csv(SAMPLE_CSV)) == 3


def test_read_json():
    assert len(read_json(SAMPLE_JSON)) == 2


def test_read_txt():
    assert len(read_txt(SAMPLE_TXT)) == 2


def test_normalize_records():
    records = ["https://example.com/test1", ""]

    result = normalize_records(records, "Test")

    assert result == [
        {
            "url": "https://example.com/test1",
            "source": "Test",
        }
    ]


def test_deduplicate_records():
    records = [
        {"url": "https://example.com/test1", "source": "CSV"},
        {"url": "https://example.com/test1", "source": "JSON"},
        {"url": "https://example.com/test1", "source": "CSV"},
    ]

    result = deduplicate_records(records)

    assert len(result) == 1
    assert result[0]["sources"] == ["CSV", "JSON"]


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_csv(tmp_path / "missing.csv")

def test_mock_feed_processing():
    def handler(request):
        return httpx.Response(
            200,
            json=[
                "https://example.invalid/test1",
                "https://example.invalid/test1",
                "https://example.invalid/test2",
            ],
        )

    transport = httpx.MockTransport(handler)

    with httpx.Client(transport=transport) as client:
        response = client.get("https://example.invalid")
        response.raise_for_status()

    records = normalize_records(response.json(), "MockFeed")
    unique_records = deduplicate_records(records)

    assert len(records) == 3
    assert len(unique_records) == 2
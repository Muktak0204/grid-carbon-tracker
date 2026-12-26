"""
__file__ = current files name
.parent = gets it parent dir
"""
import httpx, pytest
from pathlib import Path
from datetime import date, datetime as dt, timezone
from app.national_client import fetch_current, fetch_date, fetch_fw24h, fetch_pt24h
from app.errors import CarbonApiError


def make_client(status_code: int, fixture_name: str, expected_path: str) -> httpx.Client:
    fixture_file = Path(__file__).parent/"fixtures"/fixture_name
    fixture_text = fixture_file.read_text(encoding='utf-8')     # reads the file content

    def handler(request):       
        assert request.url.path == expected_path

        return httpx.Response(status_code=status_code, text=fixture_text)       # fake response of (..)

    return httpx.Client(
        transport=httpx.MockTransport(handler), 
        base_url="https://test"
    )       # client requests to handler for response



def test_fetch_current_parses_fixture():
    with make_client(200, "national_current.json", "/intensity") as client:
        response = fetch_current(client)

    assert len(response.data) == 1
    assert response.data[0].from_ == dt(2026,11,24,hour=15,minute=30, tzinfo=timezone.utc)
    assert response.data[0].intensity.actual == 174

def test_fetch_current_raises_on_400():
    with make_client(400, "error_bad_date.json", "/intensity") as client:
        with pytest.raises(CarbonApiError) as exc_info:
            fetch_current(client)        

    assert exc_info.value.status_code == 400
    assert "valid date" in exc_info.value.message

def test_fetch_current_raises_on_invalid_response():
    def handler(request):       
        assert request.url.path == "/intensity"

        return httpx.Response(status_code=502, text="Bad Getaway")       # fake response of (..)

    with httpx.Client(
        transport=httpx.MockTransport(handler), 
        base_url="https://test"
    ) as client:
        with pytest.raises(CarbonApiError) as exc_info:
            fetch_current(client)

    assert exc_info.value.status_code == 502
    assert exc_info.value.message == "Bad Getaway"



def test_fetch_date_parses_fixture():
    with make_client(200, "national_date.json", "/intensity/date/2026-11-15") as client:
        response = fetch_date(client, date(2026,11,15))

    assert response.data[0].from_ == dt(2026, 11, 15, 0, 0, tzinfo=timezone.utc)
    assert len(response.data) == 48

def test_fetch_fw24h_parses_fixture():
    with make_client(200, "national_fw24h.json", "/intensity/2024-06-06/fw24h") as client:
        response = fetch_fw24h(client, date(2024,6,6))

    assert response.data[0].from_ == dt(2024, 6, 5, 23, 30, tzinfo=timezone.utc)
    assert len(response.data) == 49

def test_fetch_pt24h_parses_fixture():
    with make_client(200, "national_pt24h.json", "/intensity/2026-11-23/pt24h") as client:
        response = fetch_pt24h(client, date(2026,11,23))

    assert response.data[0].from_ == dt(2026, 11, 22, 23, 30, tzinfo=timezone.utc)
    assert len(response.data) == 49


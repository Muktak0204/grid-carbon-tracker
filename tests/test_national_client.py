import httpx, pytest
from pathlib import Path
from datetime import datetime as dt, timezone
from app.national_client import fetch_current


def make_client(status_code: int, fixture_name: str) -> httpx.Client:
    fixture_file = Path(__file__).parent/"fixtures"/fixture_name
    fixture_text = fixture_file.read_text(encoding='utf-8')

    def handler(request):
        assert request.url.path == "/intensity"

        return httpx.Response(status_code=status_code, text=fixture_text)

    return httpx.Client(transport=httpx.MockTransport(handler), base_url="https://test")


def test_fetch_current_parses_fixture():
    with make_client(200, "national_current.json") as client:
        response = fetch_current(client)

    assert len(response.data) == 1
    assert response.data[0].from_ == dt(2026,11,24,hour=15,minute=30, tzinfo=timezone.utc)
    assert response.data[0].intensity.actual == 174


def test_fetch_current_raises_on_400():
    with make_client(200, "error_bad_date.json") as client:
        with pytest.raises(httpx.HTTPStatusError):
            response = fetch_current(client)        # code block needs to be inside


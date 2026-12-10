from httpx import Client
from app.models import IntensityResponse

def fetch_current(client: Client) -> IntensityResponse:
    r = client.get("/intensity").raise_for_status()     
    response = IntensityResponse.model_validate_json(r.text)

    return response

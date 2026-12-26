import httpx
from httpx import Client    # obj used to communicate with the API
from app.models import IntensityResponse
from app.models import ApiErrorResponse
from pydantic import ValidationError
from app.errors import CarbonApiError
import datetime


def try_raise(response: httpx.Response) -> IntensityResponse:
    if response.is_success:
        response = IntensityResponse.model_validate_json(response.text)        
        # r.text is plain text and m_v_j returns "IntensityResponse" 
        return response
    try:
        result = ApiErrorResponse.model_validate_json(response.text)
        message = result.error.message
    except ValidationError:
        message = response.text
    raise CarbonApiError(response.status_code, message)



def fetch_current(client: Client) -> IntensityResponse:
    response = client.get("/intensity")         # r is httpx response obj ()    
    return try_raise(response)

def fetch_date(client: Client, date: datetime.date) -> IntensityResponse:
    dt = date.isoformat()
    response = client.get(f"/intensity/date/{dt}")
    return try_raise(response)

def fetch_fw24h(client: Client, date: datetime.date) -> IntensityResponse:
    dt = date.isoformat()
    response = client.get(f"/intensity/{dt}/fw24h")
    return try_raise(response)

def fetch_pt24h(client: Client, date: datetime.date) -> IntensityResponse:
    dt = date.isoformat()
    response = client.get(f"/intensity/{dt}/pt24h")
    return try_raise(response)

from httpx import Client    # obj used to communicate with the API
from app.models import IntensityResponse
from app.models import ApiErrorResponse
from pydantic import ValidationError
from app.errors import CarbonApiError

def fetch_current(client: Client) -> IntensityResponse:
    r = client.get("/intensity")         # r is httpx response obj ()    

    if r.is_success:
        response = IntensityResponse.model_validate_json(r.text)        
        # r.text is plain text and m_v_j returns "IntensityResponse" 
        return response

    try:
        result = ApiErrorResponse.model_validate_json(r.text)
        message = result.error.message
    except ValidationError:
        message = r.text
    raise CarbonApiError(r.status_code, message)

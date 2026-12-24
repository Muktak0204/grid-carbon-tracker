'''
pydantic models are used to validate API's response with provided structure below

"IntensityResponse" is used to parse(model/validate) whole data at once
'''

from pydantic import BaseModel, Field
from datetime import datetime

class Intensity(BaseModel):     # intensity has 3 fields
    forecast: int
    actual: int | None
    index: str

class IntensityEntry(BaseModel):        # each entry has 2 time params [single entry in fixtures]
    from_: datetime = Field(alias="from")       # alias tells pydantic to read "from_" as "from" in json
    to: datetime
    intensity: Intensity

class IntensityResponse(BaseModel):     
    data: list[IntensityEntry]          # list of [single entries in fixtures]

class ApiError(BaseModel):
    code: str
    message: str

class ApiErrorResponse(BaseModel):
    error: ApiError
    
from pydantic import BaseModel, Field
from datetime import datetime

class Intensity(BaseModel):     # intensity has 3 fields
    forecast: int
    actual: int | None = None
    index: str

class IntensityEntry(BaseModel):        # intensity has 2 time params [single entry in fixtures]
    from_: datetime = Field(alias="from")       # = tells pydantic to read "from_" as "from" in json
    to: datetime
    intensity: Intensity

class IntensityResponse(BaseModel):     # list of [single entries in fixtures]
    data: list[IntensityEntry]
    
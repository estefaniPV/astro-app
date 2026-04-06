from fastapi import FastAPI
from datetime import datetime
from skyfield.api import utc
from app.domain.models import Location, ObservationRequest
from app.services.visibility_service import get_visibility

app = FastAPI()


@app.get("/visibility")
def visibility(lat: float, lon: float, date: str):

    request = ObservationRequest(
        location=Location(latitude=lat, longitude=lon),
        date=datetime.fromisoformat(date).replace(tzinfo=utc)
    )

    result = get_visibility(request)

    return result
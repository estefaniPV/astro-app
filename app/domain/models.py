from dataclasses import dataclass
from datetime import datetime
from typing import List


@dataclass
class Location:
    latitude: float
    longitude: float


@dataclass
class ObservationRequest:
    location: Location
    date: datetime


@dataclass
class PlanetVisibility:
    name: str
    altitude: float
    azimuth: float
    visible: bool


@dataclass
class SunTimes:
    sunrise: str
    sunset: str


@dataclass
class ObservationResult:
    planets: List[PlanetVisibility]
    sun_times: SunTimes
    constellations: List[str]
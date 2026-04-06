from datetime import datetime
from skyfield import almanac
from skyfield.api import load, Topos
from app.domain.models import (
    ObservationRequest,
    ObservationResult,
    PlanetVisibility,
    SunTimes
)

# Cargar datos astronómicos (solo se descarga una vez)
ts = load.timescale()
planets = load('de421.bsp')


def is_visible(altitude):
    return bool(altitude.degrees > 0)


def calculate_planet_visibility(request: ObservationRequest):
    earth = planets['earth']

    location = Topos(
        latitude_degrees=request.location.latitude,
        longitude_degrees=request.location.longitude
    )

    t = ts.from_datetime(request.date)

    planet_names = [
    ("mercury", "Mercury"),
    ("venus", "Venus"),
    ("mars", "Mars"),
    ("jupiter barycenter", "Jupiter"),
    ("saturn barycenter", "Saturn")
    ]

    result = []

    for key, display_name in planet_names:
        planet = planets[key]

        astrometric = earth + location
        observation = astrometric.at(t).observe(planet)
        alt, az, distance = observation.apparent().altaz()
    
        result.append(
            PlanetVisibility(
                name=display_name,
                altitude=float(alt.degrees),
                azimuth=float(az.degrees),
                visible=bool(is_visible(alt))
            )   
        )

    return result




def calculate_sun_times(request: ObservationRequest):
    earth = planets['earth']

    location = Topos(
        latitude_degrees=request.location.latitude,
        longitude_degrees=request.location.longitude
    )

    t0 = ts.from_datetime(request.date.replace(hour=0, minute=0, second=0))
    t1 = ts.from_datetime(request.date.replace(hour=23, minute=59, second=59))

    f = almanac.sunrise_sunset(planets, location)
    times, events = almanac.find_discrete(t0, t1, f)

    sunrise = None
    sunset = None

    for t, event in zip(times, events):
        if event == 1:
            sunrise = t.utc_iso()
        else:
            sunset = t.utc_iso()

    return SunTimes(
        sunrise=sunrise,
        sunset=sunset
    )


def get_constellations():
    return [
        "Orion",
        "Ursa Major",
        "Cassiopeia",
        "Scorpius"
    ]

def get_visibility(request: ObservationRequest) -> ObservationResult:

    planets = calculate_planet_visibility(request)
    sun_times = calculate_sun_times(request)
    constellations = get_constellations()

    return ObservationResult(
        planets=planets,
        sun_times=sun_times,
        constellations=constellations
    )
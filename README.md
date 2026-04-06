# 🔭 AstroAPI + AstroDashboard

A astronomical observation API built with **Python + FastAPI** and an interactive dashboard built with **R + Shiny**. Given a location (latitude/longitude) and a date, the system calculates which planets are visible in the sky, their position, sunrise/sunset times, and visible constellations.

<img src="assets/dashboard.png" width="700" alt="AstroDashboard main view"/>
<img src="assets/api.png" width="700" alt="API response example"/>
<img src="assets/map.png" width="700" alt="Interactive map"/>
<img src="assets/graficoaltitud.png" width="700" alt="Graphic altitude"/>
---

## 📁 Project Structure

```
astro-api/
│
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py           # FastAPI endpoints
│   ├── core/
│   │   └── __init__.py         # App configuration
│   ├── domain/
│   │   ├── __init__.py
│   │   └── models.py           # Domain models (Planet, Observation...)
│   ├── infrastructure/
│   │   └── __init__.py         # External libraries (Skyfield)
│   ├── services/
│   │   ├── __init__.py
│   │   └── visibility_service.py  # Business logic
│   └── __init__.py
│
├── dashboard/
│   └── app.R                   # R Shiny dashboard
│
├── de421.bsp                   # Planetary ephemeris (auto-downloaded, not in git)
├── main.py                     # App entry point
├── requirements.txt            # Python dependencies
├── requirements.R              # R dependencies
├── .gitignore
└── README.md
```

---

## 🧩 Architecture

The project follows a **Clean Architecture (lightweight)** with a service layer:

- **`domain/`** — pure data models with no external dependencies
- **`services/`** — all business logic (astronomical calculations)
- **`api/`** — FastAPI routes that call the service layer
- **`infrastructure/`** — integration with external libraries (Skyfield, ephemeris data)

---

## 🚀 Getting Started

### Prerequisites

**System libraries** (Ubuntu/Debian):
```bash
sudo apt install libudunits2-dev libgdal-dev libproj-dev libgeos-dev -y
```

**Python 3.10+** and **R 4.1+** must be installed.

---

### 1. Clone the repository

```bash
git clone https://github.com/estefaniPV/astro-app.git
cd astro-api
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the API

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

### 4. Install R dependencies

In the R console:
```r
source("requirements.R")
```

### 5. Run the dashboard

In a second terminal or from RStudio:
```r
shiny::runApp("dashboard/app.R")
```

---

## 🌐 API Reference

### `GET /visibility`

Returns planetary visibility, sun times, and constellations for a given location and date.

**Parameters:**

| Parameter | Type   | Description                          | Example         |
|-----------|--------|--------------------------------------|-----------------|
| `lat`     | float  | Latitude in decimal degrees          | `41.38`         |
| `lon`     | float  | Longitude in decimal degrees         | `2.17`          |
| `date`    | string | Date and time in ISO 8601 format     | `2026-04-06` |

**Example request:**
```
GET http://127.0.0.1:8000/visibility?lat=41.38&lon=2.17&date=2026-04-06

```

**Example response:**
```json
{
  "planets": [
    {
      "name": "Mars",
      "altitude": 32.5,
      "azimuth": 185.3,
      "visible": true
    },
    {
      "name": "Jupiter",
      "altitude": -5.2,
      "azimuth": 310.1,
      "visible": false
    }
  ],
  "sun_times": {
    "sunrise": "2024-03-20T05:54:07Z",
    "sunset": "2024-03-20T18:03:51Z"
  },
  "constellations": [
    "Orion",
    "Ursa Major",
    "Cassiopeia",
    "Scorpius"
  ]
}
```

**Notes:**
- A planet is considered **visible** when its altitude is above 0°
- Times are returned in **UTC**
- For best results, use nighttime hours (after sunset, before sunrise)

---

## 📊 Dashboard Features

The R Shiny dashboard connects directly to the FastAPI backend and provides three views:

### 🏠 Main Dashboard
- **Value boxes** — number of visible planets, best planet, sunrise and sunset times
- **Planet cards** — each planet with its altitude, azimuth, and a VISIBLE/HIDDEN badge
- **Sun times** — sunrise and sunset for the selected location and date
- **Constellations** — list of visible constellations

### 📈 Altitude Chart
- Calculates 24 API calls (one per hour) for the selected date
- Plots the altitude curve of each planet throughout the day
- Helps identify the **best observation window**

### 🗺️ Interactive Map
- Dark map powered by **Leaflet + CartoDB DarkMatter**
- Click anywhere on the map to update the observation coordinates automatically

---

## 🔭 How It Works

### Astronomical Calculations (Python + Skyfield)

1. **Skyfield** loads the `de421.bsp` ephemeris file (NASA/JPL planetary data)
2. For each planet, the observer's position (`Topos`) is combined with Earth's position
3. The apparent altitude and azimuth are calculated using `altaz()`
4. A planet is **visible** if `altitude > 0°`
5. Sunrise and sunset are calculated using `skyfield.almanac`

### Planets tracked
- ☿ Mercury
- ♀ Venus
- ♂ Mars
- ♃ Jupiter
- ♄ Saturn

---

## 🛠️ Tech Stack

| Layer       | Technology          |
|-------------|---------------------|
| API         | Python, FastAPI      |
| Astronomy   | Skyfield, de421.bsp  |
| Data models | Python dataclasses   |
| Dashboard   | R, Shiny             |
| Maps        | Leaflet              |
| Charts      | ggplot2              |
| HTTP client | httr, jsonlite       |

---

## 📦 Dependencies

### Python
```
fastapi==0.110.0
uvicorn[standard]==0.29.0
skyfield==1.46
pydantic==2.6.4
httpx==0.27.0
```

### R
```
shiny, shinydashboard, httr, jsonlite,
ggplot2, dplyr, leaflet, lubridate
```

---

## ⚠️ Known Limitations

- The `de421.bsp` ephemeris file covers years **1900–2050**
- Constellations are currently **static** (not calculated dynamically)
- The 24-hour altitude chart makes **24 sequential API calls** — this may take a few seconds
- All times are in **UTC** — local time conversion is not yet implemented

---

## 🔮 Future Improvements

- [ ] Dynamic constellation calculation based on location and date
- [ ] Local timezone support
- [ ] Add more planets (Uranus, Neptune)
- [ ] Moon phase and visibility
- [ ] Best observation time recommendation ("Best hour to observe Mars tonight")
- [ ] Astrobiological signal analysis with **Bioconductor**
- [ ] Database layer to cache observations
- [ ] Unit and integration tests

---

## 📄 License

This project was developed for academic purposes.

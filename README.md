# نَفَس — NAFAS

لوحة إنذار مبكر لجودة الهوا في بورسعيد وبورفؤاد، مبنية كلها على بيانات مفتوحة.

**NAFAS** is an open-data early-warning dashboard for air quality in Port Said and Port Fouad, Egypt.
It shows today's air, a 24-hour forecast, five years of history, wind-based source attribution, and
NASA satellite imagery of dust moving over the Delta and the Suez Canal.

## What it does

- **النهاردة** — live PM2.5 (Open-Meteo / CAMS), a 24-hour forecast with an alert when the WHO daily
  limit (15 µg/m³) is expected to be exceeded, and where the air is coming from based on wind direction.
- **التاريخ** — five years of daily history (1,825 days, 2022-01-01 → today): monthly climatology,
  year-by-year table, and average pollution by wind sector.
- **الخريطة** — NASA GIBS daily satellite layers (true colour, aerosol optical depth, land surface
  temperature) over Port Said, Port Fouad and the Suez Canal, with a date picker.
- **المنهجية** — the method, the sources, and the limits of the data.

## Data sources (all open, no keys)

| Source | What we use |
| --- | --- |
| [Open-Meteo Air Quality](https://open-meteo.com/en/docs/air-quality-api) | PM2.5, PM10, dust, NO₂, SO₂, CO — hourly, CAMS global model |
| [Open-Meteo Archive](https://open-meteo.com/en/docs/historical-weather-api) | wind speed and direction, temperature (ERA5) |
| [IMF PortWatch](https://portwatch.imf.org/) | daily ship counts for Port Said and Suez Canal transits |
| [NASA GIBS](https://earthdata.nasa.gov/gibs) | daily MODIS Terra satellite imagery |
| [WHO 2021](https://www.who.int/news-room/fact-sheets/detail/ambient-(outdoor)-air-quality-and-health) | daily PM2.5 guideline: 15 µg/m³ |

## What the data showed (2022-01-01 → 2026-12-30)

- Mean PM2.5 = 14.6 µg/m³; 39% of days above the WHO daily limit; worst day 61.9 µg/m³.
- Dust is the strongest driver: correlation with PM2.5 = 0.70 (PM10 = 0.85, NO₂ = 0.47, SO₂ = 0.47).
- Daily ship traffic in the canal shows almost no relationship (0.05), so ships are not what moves
  day-to-day pollution here — dust and local sources are.
- Wind matters: air arriving from the south/southwest averages 16.4 µg/m³, from the north/northeast 12.2.

## Honest limits

The numbers come from a **model** (CAMS) on a grid of roughly 11 km, not from a ground sensor.
They describe the area, not your street. Source attribution is a statistical inference from wind
sector and correlations, not a measurement. The tool is for early warning and awareness, not a
replacement for a certified monitoring station.

## Running it

Static site, no build step, no server: open `index.html`. `data.json` holds the baked daily history;
`fetch.py` rebuilds it, `stats.py` recomputes the summary statistics.

Student project — The Earth Prize 2027.

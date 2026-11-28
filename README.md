# cambridge_weather

Fetches the past year of daily weather data for Cambridge, UK, and displays it as two interactive charts.

## What it does

`weather.py` requests daily historical data from the [Open-Meteo](https://open-meteo.com/) archive API. No API key is needed. It loads the response into a pandas DataFrame indexed by date, prints the first few rows to the terminal, and opens two Plotly charts in your browser:

- **Temperature range:** the daily maximum and minimum, with the band between them shaded, and the daily mean as a line.
- **Wind rose:** a polar bar chart of each day's maximum wind speed against that day's dominant wind direction, coloured by speed.

The request covers the following daily variables, although only the temperature and wind fields are charted:

- **Temperature:** maximum, minimum, mean, and apparent maximum and minimum
- **Precipitation:** total precipitation, rain, snowfall, precipitation hours and maximum precipitation probability
- **Wind:** maximum wind speed, maximum gusts and dominant direction
- **Sun and evaporation:** sunshine duration, daylight duration, shortwave radiation and reference evapotranspiration (ET₀)

## Running it

```bash
pip install requests pandas plotly
python3 weather.py
```

## Changing the location or period

Edit the `params` dictionary at the top of `weather.py`:

- `latitude` and `longitude`: currently central Cambridge (52.2053, 0.1218)
- `timezone`: currently `Europe/London`
- `past_days`: currently 365
- `daily`: the list of variables to request

## Credits

Weather data from [Open-Meteo.com](https://open-meteo.com/).

## Licence

MIT. See [LICENSE](LICENSE).

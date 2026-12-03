# Part 3: A tested data pipeline

In this part I took the cleaning steps from the notebooks and turned them into Python modules, so the whole process can be run again with one command and checked with tests.

## How it fits together

| File | Job |
|---|---|
| `config.py` | Every setting in one place: database path, query, column fixes, data URLs, regex patterns |
| `data_ingestion.py` | Connects to the database, runs SQL queries and reads CSV files from the web, with logging |
| `field_data_processor.py` | `FieldDataProcessor` loads the survey, swaps the mislabelled columns, fixes crop names and elevations, and adds each field's weather station |
| `weather_data_processor.py` | `WeatherDataProcessor` reads the station messages, extracts each value with regex and works out station means |
| `hypothesis_testing.py` | Welch's t-test for each measurement at each station |
| `validate_data.py` | pytest checks on the cleaned data |
| `run_pipeline.py` | Runs everything |

## Running it

```
python run_pipeline.py --save
pytest validate_data.py -v
```

## Results

All 7 validation tests pass. While writing them I found 28 crop names with a trailing space (`'wheat '`, `'tea '`, `'cassava '`) that the original cleaning step missed, so `apply_corrections()` now strips them.

The t-tests found no significant difference between the survey and the weather stations for temperature, rainfall or pollution at any of the five stations (all p > 0.15). So the gaps seen in Part 2 are within normal sampling variation, and the survey's weather data can be used.

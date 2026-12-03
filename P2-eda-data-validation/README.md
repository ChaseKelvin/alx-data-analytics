# Part 2: Exploratory analysis and data validation

Before building anything on the survey data, I needed to know whether it could be trusted.

## What I did

- Looked at the distribution of every numerical variable with KDE plots, and at how variables relate to each other and to crop yields, including violin plots of rainfall by crop.
- Weather stations send their readings as free-text messages in several formats, some in Chinese. I wrote regular expressions to pull out the temperature, rainfall and pollution values.
- Linked each field to its nearest weather station and compared the station averages with the survey averages.

## Result

Only 7 of the 15 station averages were within 1.5% of the survey averages. Temperature matched well at every station, but rainfall and pollution did not. That difference is what Part 3 tests properly.

## Files

- `eda_and_validation.ipynb`: the notebook
- `Weather_station_data.csv`, `Weather_data_field_mapping.csv`: weather station messages and the field-to-station mapping
- `Maji_Ndogo_farm_survey_small.db`: the survey database

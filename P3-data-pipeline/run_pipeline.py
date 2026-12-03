"""
Run the full pipeline: load and clean the field survey, load and parse the weather
station messages, then test whether the two sources agree.

    python run_pipeline.py          # run the pipeline and the hypothesis tests
    python run_pipeline.py --save   # also save sample CSVs for validate_data.py
"""
import sys

from config import config_params
from field_data_processor import FieldDataProcessor
from weather_data_processor import WeatherDataProcessor
from hypothesis_testing import hypothesis_results

field_processor = FieldDataProcessor(config_params, logging_level="NONE")
field_processor.process()
field_df = field_processor.df

weather_processor = WeatherDataProcessor(config_params, logging_level="NONE")
weather_processor.process()
weather_df = weather_processor.weather_df

print(f"Field survey: {field_df.shape[0]} rows x {field_df.shape[1]} columns")
print(f"Weather station messages: {weather_df.shape[0]} rows")

if "--save" in sys.argv:
    field_df.to_csv("sampled_field_df.csv", index=False)
    weather_df.to_csv("sampled_weather_df.csv", index=False)
    print("Saved sampled_field_df.csv and sampled_weather_df.csv")

# The field survey calls the temperature column Ave_temps
field_df = field_df.rename(columns={"Ave_temps": "Temperature"})
print("\nDo the field survey and the weather stations agree? (alpha = 0.05)")
hypothesis_results(field_df, weather_df, ["Temperature", "Pollution_level", "Rainfall"])

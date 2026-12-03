"""
Data validation tests, run with `pytest validate_data.py -v`.
Run `python run_pipeline.py --save` first to write the two sample CSV files.
"""
import pandas as pd

field_df = pd.read_csv("sampled_field_df.csv")
weather_df = pd.read_csv("sampled_weather_df.csv")


def test_read_weather_dataframe_shape():
    assert weather_df.shape[1] == 4, "Weather DataFrame shape is not as expected."


def test_read_field_dataframe_shape():
    assert field_df.shape[1] == 19, "Field DataFrame shape is not as expected."


def test_weather_dataframe_columns():
    expected = ["Weather_station_ID", "Message", "Measurement", "Value"]
    assert all(c in weather_df.columns for c in expected)


def test_field_dataframe_columns():
    expected = [
        "Field_ID", "Elevation", "Latitude", "Longitude", "Location", "Slope", "Rainfall",
        "Min_temperature_C", "Max_temperature_C", "Ave_temps", "Soil_fertility", "Soil_type",
        "pH", "Pollution_level", "Plot_size", "Annual_yield", "Crop_type", "Standard_yield",
        "Weather_station",
    ]
    assert all(c in field_df.columns for c in expected)


def test_field_dataframe_non_negative_elevation():
    assert not (field_df["Elevation"] < 0).any(), "Elevation contains negative values."


def test_crop_types_are_valid():
    valid = ["cassava", "tea", "wheat", "potato", "banana", "coffee", "rice", "maize"]
    assert field_df["Crop_type"].isin(valid).all(), "Invalid crop types found."


def test_positive_rainfall_values():
    assert (weather_df[weather_df["Measurement"] == "Rainfall"]["Value"] >= 0).all()

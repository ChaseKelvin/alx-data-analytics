"""
weather_data_processor.py
--------------------------
Module for processing weather station sensor data from CSV files.

This module provides the WeatherDataProcessor class, which handles:
- Loading weather station data from a web URL
- Extracting measurement values (Rainfall, Temperature, Pollution_level) from text messages
- Processing all messages to populate Measurement and Value columns
- Calculating mean values per weather station and measurement type

Classes:
    WeatherDataProcessor: Manages loading and processing of weather station sensor data.
"""

import re
import numpy as np
import pandas as pd
import logging
from data_ingestion import read_from_web_CSV


class WeatherDataProcessor:
    """
    Processes weather station sensor data.

    This class loads weather data from a web CSV, extracts numeric measurements
    from text messages using regular expressions, and stores the results in a
    structured DataFrame.

    Attributes:
        weather_station_data (str): URL to the weather station CSV.
        patterns (dict): Regex patterns for extracting measurements.
        weather_df (pd.DataFrame): The processed weather DataFrame.
    """

    def __init__(self, config_params, logging_level="INFO"):
        """
        Initialises WeatherDataProcessor with configuration parameters.

        Parameters:
            config_params (dict): Dictionary of configuration values including:
                - 'weather_csv_path': URL to the weather station CSV.
                - 'regex_patterns': Dict of regex patterns for each measurement type.
            logging_level (str): Logging level ('INFO', 'DEBUG', or 'NONE').
        """
        self.weather_station_data = config_params['weather_csv_path']
        self.patterns = config_params['regex_patterns']
        self.weather_df = None  # Initialize weather_df as None or as an empty DataFrame
        self.initialize_logging(logging_level)

    def initialize_logging(self, logging_level):
        """
        Sets up logging for this instance of WeatherDataProcessor.

        Parameters:
            logging_level (str): The logging level ('DEBUG', 'INFO', or 'NONE').
        """
        logger_name = __name__ + ".WeatherDataProcessor"
        self.logger = logging.getLogger(logger_name)
        self.logger.propagate = False  # Prevents log messages from being propagated to the root logger

        if logging_level.upper() == "DEBUG":
            log_level = logging.DEBUG
        elif logging_level.upper() == "INFO":
            log_level = logging.INFO
        elif logging_level.upper() == "NONE":  # Option to disable logging
            self.logger.disabled = True
            return
        else:
            log_level = logging.INFO  # Default to INFO

        self.logger.setLevel(log_level)

        if not self.logger.handlers:
            ch = logging.StreamHandler()  # Create console handler
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            ch.setFormatter(formatter)
            self.logger.addHandler(ch)

    def weather_station_mapping(self):
        """
        Loads weather station data from the web CSV into self.weather_df.
        """
        self.weather_df = read_from_web_CSV(self.weather_station_data)
        self.logger.info("Successfully loaded weather station data from the web.")

    def extract_measurement(self, message):
        """
        Extracts a numeric measurement value from a given message string.

        Uses regex patterns to identify and extract values for Rainfall,
        Temperature, or Pollution_level from a sensor text message.

        Parameters:
            message (str): A string message from a weather sensor.

        Returns:
            tuple: (key, value) where key is the measurement type (str) and
                   value is the numeric measurement (float), or (None, None)
                   if no match is found.
        """
        for key, pattern in self.patterns.items():
            match = re.search(pattern, message)
            if match:
                self.logger.debug(f"Measurement extracted: {key}")
                return key, float(next((x for x in match.groups() if x is not None)))
        self.logger.debug("No measurement match found.")
        return None, None

    def process_messages(self):
        """
        Applies extract_measurement to all messages in self.weather_df.

        Adds 'Measurement' and 'Value' columns to self.weather_df.

        Returns:
            pd.DataFrame: The weather DataFrame with Measurement and Value columns.
        """
        if self.weather_df is not None:
            result = self.weather_df['Message'].apply(self.extract_measurement)
            self.weather_df['Measurement'], self.weather_df['Value'] = zip(*result)
            self.logger.info("Messages processed and measurements extracted.")
        else:
            self.logger.warning("weather_df is not initialized, skipping message processing.")
        return self.weather_df

    def calculate_means(self):
        """
        Calculates mean values per weather station and measurement type.

        Returns:
            pd.DataFrame: A pivoted DataFrame of mean values, or None if weather_df
                          is not initialised.
        """
        if self.weather_df is not None:
            means = self.weather_df.groupby(by=['Weather_station_ID', 'Measurement'])['Value'].mean()
            self.logger.info("Mean values calculated.")
            return means.unstack()
        else:
            self.logger.warning("weather_df is not initialized, cannot calculate means.")
            return None

    def process(self):
        """
        Runs the full weather data processing pipeline:
        1. Load weather station data from web CSV
        2. Extract measurements from messages
        """
        self.weather_station_mapping()  # Load and assign data to weather_df
        self.process_messages()  # Process messages to extract measurements
        self.logger.info("Data processing completed.")

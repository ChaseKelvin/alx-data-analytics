"""
field_data_processor.py
-----------------------
Module for processing and cleaning field (agricultural) data from the Maji Ndogo database.

This module provides the FieldDataProcessor class, which handles:
- Ingesting SQL data from the database
- Renaming/swapping columns
- Applying data corrections
- Mapping weather station data to field data
- Running a complete processing pipeline

Classes:
    FieldDataProcessor: Manages the full data ingestion and cleaning pipeline for field data.
"""

import pandas as pd
import logging
from data_ingestion import create_db_engine, query_data, read_from_web_CSV


class FieldDataProcessor:
    """
    Processes field survey data from a SQL database.

    This class ingests data from a SQLite database, applies a series of
    cleaning and transformation steps, and merges weather station mapping
    data onto the field DataFrame.

    Attributes:
        db_path (str): Path to the SQLite database.
        sql_query (str): SQL query used to load field data.
        columns_to_rename (dict): Columns to swap names (e.g., Annual_yield <-> Crop_type).
        values_to_rename (dict): Crop type corrections (e.g., 'cassaval' -> 'cassava').
        weather_map_data (str): URL to the weather data field mapping CSV.
        df (pd.DataFrame): The processed DataFrame.
        engine: SQLAlchemy engine object.
    """

    def __init__(self, config_params, logging_level="INFO"):
        """
        Initialises FieldDataProcessor with configuration parameters.

        Parameters:
            config_params (dict): Dictionary of configuration values including:
                - 'db_path': Path to the database.
                - 'sql_query': SQL query to retrieve data.
                - 'columns_to_rename': Dict of columns to swap.
                - 'values_to_rename': Dict of crop type corrections.
                - 'weather_mapping_csv': URL to the weather station mapping CSV.
            logging_level (str): Logging level ('INFO', 'DEBUG', or 'NONE').
        """
        self.db_path = config_params['db_path']
        self.sql_query = config_params['sql_query']
        self.columns_to_rename = config_params['columns_to_rename']
        self.values_to_rename = config_params['values_to_rename']
        self.weather_map_data = config_params['weather_mapping_csv']

        self.initialize_logging(logging_level)
        self.df = None
        self.engine = None

    def initialize_logging(self, logging_level):
        """
        Sets up logging for this instance of FieldDataProcessor.

        Parameters:
            logging_level (str): The logging level ('DEBUG', 'INFO', or 'NONE').
        """
        logger_name = __name__ + ".FieldDataProcessor"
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

    def ingest_sql_data(self):
        """
        Connects to the database and loads field data into self.df.

        Returns:
            pd.DataFrame: The raw field data loaded from the database.
        """
        self.engine = create_db_engine(self.db_path)
        self.df = query_data(self.engine, self.sql_query)
        self.logger.info("Sucessfully loaded data.")
        return self.df

    def rename_columns(self):
        """
        Swaps the names of two columns specified in self.columns_to_rename.

        The swap is done safely using a temporary column name to avoid conflicts.
        Modifies self.df in place.
        """
        column1, column2 = list(self.columns_to_rename.keys())[0], list(self.columns_to_rename.values())[0]
        temp_name = "__temp_name_for_swap__"
        while temp_name in self.df.columns:
            temp_name += "_"
        self.df = self.df.rename(columns={column1: temp_name, column2: column1})
        self.df = self.df.rename(columns={temp_name: column2})
        self.logger.info(f"Swapped columns: {column1} with {column2}")

    def apply_corrections(self, column_name='Crop_type', abs_column='Elevation'):
        """
        Applies data corrections to the DataFrame.

        - Takes the absolute value of the elevation column.
        - Strips stray spaces from crop names (28 records such as 'wheat ').
        - Corrects misspelled crop type values using self.values_to_rename.

        Parameters:
            column_name (str): Name of the crop type column. Default is 'Crop_type'.
            abs_column (str): Name of the elevation column. Default is 'Elevation'.
        """
        self.df[abs_column] = self.df[abs_column].abs()
        self.df[column_name] = self.df[column_name].str.strip().apply(
            lambda crop: self.values_to_rename.get(crop, crop)
        )

    def weather_station_mapping(self):
        """
        Reads the weather station field mapping CSV from the web.

        Returns:
            pd.DataFrame: The weather station mapping DataFrame.
        """
        return read_from_web_CSV(self.weather_map_data)

    def process(self):
        """
        Runs the full data processing pipeline in order:
        1. Ingest SQL data
        2. Rename/swap columns
        3. Apply corrections
        4. Merge weather station mapping
        5. Drop unnamed index column
        """
        self.ingest_sql_data()
        self.rename_columns()
        self.apply_corrections()
        weather_map_df = self.weather_station_mapping()
        self.df = self.df.merge(weather_map_df, on='Field_ID', how='left')
        self.df = self.df.drop(columns="Unnamed: 0")

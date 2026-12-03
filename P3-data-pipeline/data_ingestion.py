"""
data_ingestion.py
-----------------
Module for ingesting data from SQL databases and web CSV files.

This module provides functions to:
- Create a SQLAlchemy database engine
- Query data from the database into a Pandas DataFrame
- Read CSV files from a web URL into a Pandas DataFrame

Functions:
    create_db_engine(db_path): Creates and returns a SQLAlchemy engine.
    query_data(engine, sql_query): Executes a SQL query and returns a DataFrame.
    read_from_web_CSV(URL): Reads a CSV file from a URL and returns a DataFrame.
"""

from sqlalchemy import create_engine, text
import logging
import pandas as pd

# Name our logger so we know that logs from this module come from the data_ingestion module
logger = logging.getLogger('data_ingestion')
# Set a basic logging message up that prints out a timestamp, the name of our logger, and the message
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')


def create_db_engine(db_path):
    """
    Creates and returns a SQLAlchemy database engine.

    Parameters:
        db_path (str): The database connection string (e.g., 'sqlite:///mydb.db').

    Returns:
        engine: A SQLAlchemy engine object connected to the specified database.

    Raises:
        ImportError: If SQLAlchemy is not installed.
        Exception: If the engine cannot be created.
    """
    try:
        engine = create_engine(db_path)
        # Test connection
        with engine.connect() as conn:
            pass
        # test if the database engine was created successfully
        logger.info("Database engine created successfully.")
        return engine  # Return the engine object if it all works well
    except ImportError as e:  # If we get an ImportError, inform the user SQLAlchemy is not installed
        logger.error("SQLAlchemy is required to use this function. Please install it first.")
        raise e
    except Exception as e:  # If we fail to create an engine inform the user
        logger.error(f"Failed to create database engine. Error: {e}")
        raise e


def query_data(engine, sql_query):
    """
    Executes a SQL query using the provided engine and returns the result as a DataFrame.

    Parameters:
        engine: A SQLAlchemy engine object.
        sql_query (str): The SQL query string to execute.

    Returns:
        pd.DataFrame: A DataFrame containing the query results.

    Raises:
        ValueError: If the query returns an empty DataFrame.
        Exception: If the query fails.
    """
    try:
        with engine.connect() as connection:
            df = pd.read_sql_query(text(sql_query), connection)
        if df.empty:
            # Log a message or handle the empty DataFrame scenario as needed
            msg = "The query returned an empty DataFrame."
            logger.error(msg)
            raise ValueError(msg)
        logger.info("Query executed successfully.")
        return df
    except ValueError as e:
        logger.error(f"SQL query failed. Error: {e}")
        raise e
    except Exception as e:
        logger.error(f"An error occurred while querying the database. Error: {e}")
        raise e


def read_from_web_CSV(URL):
    """
    Reads a CSV file from a web URL and returns it as a DataFrame.

    Parameters:
        URL (str): The URL pointing to the CSV file.

    Returns:
        pd.DataFrame: A DataFrame containing the CSV data.

    Raises:
        pd.errors.EmptyDataError: If the URL does not point to a valid CSV file.
        Exception: If the CSV file cannot be read.
    """
    try:
        df = pd.read_csv(URL)
        logger.info("CSV file read successfully from the web.")
        return df
    except pd.errors.EmptyDataError as e:
        logger.error("The URL does not point to a valid CSV file. Please check the URL and try again.")
        raise e
    except Exception as e:
        logger.error(f"Failed to read CSV from the web. Error: {e}")
        raise e

"""
hypothesis_testing.py
---------------------
Checks whether the weather values recorded in the field survey agree with the
weather station readings, station by station, using Welch's t-test.

H0: the field survey and the weather station have the same mean for a measurement.
H1: the means differ.
"""

from scipy.stats import ttest_ind


def filter_field_data(df, station_id, measurement):
    """Return the field survey values of `measurement` for one weather station."""
    return df[df["Weather_station"] == station_id][measurement]


def filter_weather_data(df, station_id, measurement):
    """Return the weather station readings of `measurement` for one station."""
    return df[(df["Weather_station_ID"] == station_id) & (df["Measurement"] == measurement)]["Value"]


def run_ttest(column_a, column_b):
    """Two-sided Welch's t-test (unequal variances). Returns (t statistic, p-value)."""
    return ttest_ind(column_a, column_b, equal_var=False, alternative="two-sided")


def print_ttest_results(station_id, measurement, p_val, alpha):
    """Print whether the null hypothesis is rejected at the given alpha."""
    if p_val <= alpha:
        print(f"   Significant difference in {measurement} detected at Station {station_id} "
              f"(p = {p_val:.5f} <= {alpha}). Null hypothesis rejected.")
    else:
        print(f"   No significant difference in {measurement} detected at Station {station_id} "
              f"(p = {p_val:.5f} > {alpha}). Null hypothesis not rejected.")


def hypothesis_results(field_df, weather_df, list_measurements_to_compare, alpha=0.05):
    """Run the t-test for every measurement at every weather station."""
    station_ids = weather_df["Weather_station_ID"].unique()
    for measurement in list_measurements_to_compare:
        for station_id in sorted(station_ids):
            field_values = filter_field_data(field_df, station_id, measurement)
            weather_values = filter_weather_data(weather_df, station_id, measurement)
            t_stat, p_val = run_ttest(field_values, weather_values)
            print_ttest_results(station_id, measurement, p_val, alpha)

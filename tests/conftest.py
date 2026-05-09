"""Test configuration and fixtures"""

import pytest
import pandas as pd


@pytest.fixture
def sample_car_data():
    """Sample car data for testing"""
    return pd.DataFrame({
        "Car Name": ["Toyota Corolla 2020", "Honda Civic 2019", "Suzuki Alto 2021"],
        "City": ["Karachi", "Lahore", "Islamabad"],
        "Year": [2020, 2019, 2021],
        "Price": [3500000, 4200000, 1800000],
        "Fuel": ["Petrol", "Petrol", "Petrol"],
        "Transmission": ["Automatic", "Manual", "Manual"],
        "KM": [50000, 75000, 20000],
        "CC": [1800, 1800, 1000]
    })

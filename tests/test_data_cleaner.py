"""Test suite for data cleaner"""

import pytest
import pandas as pd
import numpy as np
from src.utils.data_cleaner import DataCleaner


class TestDataCleaner:
    """Test cases for DataCleaner class"""

    @pytest.fixture
    def sample_data(self):
        """Create sample data for testing"""
        return pd.DataFrame({
            "Car Name": ["Toyota Corolla 2020", "Honda Civic 2019"],
            "City": ["  Karachi  ", "Lahore"],
            "Details": "2020 | 50,000 km | Petrol | 1800 cc | Automatic | 5 Grade",
            "Price": ["PKR 35 lacs", "PKR 1.5 crore"]
        })

    def test_cleaner_initialization(self, sample_data):
        """Test cleaner initializes with DataFrame"""
        cleaner = DataCleaner(sample_data)
        assert isinstance(cleaner.df, pd.DataFrame)
        assert len(cleaner.df) == 2

    def test_clean_city(self, sample_data):
        """Test city cleaning removes whitespace"""
        cleaner = DataCleaner(sample_data)
        cleaner.clean_city()
        assert cleaner.df["City"].iloc[0] == "Karachi"
        assert cleaner.df["City"].iloc[1] == "Lahore"

    def test_add_brand_column(self, sample_data):
        """Test brand extraction from car name"""
        cleaner = DataCleaner(sample_data)
        cleaner.add_brand_column()
        assert "Brand" in cleaner.df.columns
        assert cleaner.df["Brand"].iloc[0] == "Toyota"
        assert cleaner.df["Brand"].iloc[1] == "Honda"

    def test_remove_duplicates(self):
        """Test duplicate removal"""
        df = pd.DataFrame({
            "Car Name": ["Toyota Corolla", "Toyota Corolla", "Honda Civic"],
            "Price": [3000000, 3000000, 3500000]
        })
        cleaner = DataCleaner(df)
        cleaner.remove_duplicates()
        assert len(cleaner.df) == 2


# Add more tests as needed

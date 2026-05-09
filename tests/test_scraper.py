"""Test suite for PakWheels scraper"""

import pytest
from src.scraper.pakwheels_scraper import PakWheelsScraper


class TestPakWheelsScraper:
    """Test cases for PakWheelsScraper class"""

    def test_scraper_initialization(self):
        """Test scraper initializes correctly"""
        scraper = PakWheelsScraper(city="karachi")
        assert scraper.city == "karachi"
        assert "karachi" in scraper.url.lower()

    def test_scraper_custom_headers(self):
        """Test scraper accepts custom headers"""
        custom_headers = {"User-Agent": "Custom Agent"}
        scraper = PakWheelsScraper(headers=custom_headers)
        assert scraper.headers == custom_headers

    def test_extract_car_data_with_none(self):
        """Test extract_car_data handles None gracefully"""
        scraper = PakWheelsScraper()
        result = scraper.extract_car_data(None)
        assert result is None

    @pytest.mark.parametrize("city", ["karachi", "lahore", "islamabad"])
    def test_different_cities(self, city):
        """Test scraper works with different cities"""
        scraper = PakWheelsScraper(city=city)
        assert city.lower() in scraper.url.lower()


# Add more tests as needed

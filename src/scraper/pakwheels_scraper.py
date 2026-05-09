"""
PakWheels Web Scraper Module
Extracts vehicle listing data from PakWheels website
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from typing import List, Dict, Optional
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PakWheelsScraper:
    """Scraper for extracting car listings from PakWheels"""

    BASE_URL = "https://www.pakwheels.com/used-cars/search/-/"

    def __init__(self, city: str = "karachi", headers: Optional[Dict] = None):
        """
        Initialize the scraper

        Args:
            city: City to search for cars (default: karachi)
            headers: Custom headers for requests
        """
        self.city = city.lower()
        self.url = f"{self.BASE_URL}ct_{self.city}/"
        self.headers = headers or {"User-Agent": "Mozilla/5.0"}
        self.all_cars = []

    def fetch_page(self, page_num: int = 1) -> Optional[BeautifulSoup]:
        """
        Fetch a single page from PakWheels

        Args:
            page_num: Page number to fetch

        Returns:
            BeautifulSoup object or None if request fails
        """
        try:
            url = f"{self.url}?page={page_num}" if page_num > 1 else self.url
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.text, "html.parser")
        except requests.RequestException as e:
            logger.error(f"Error fetching page {page_num}: {e}")
            return None

    def extract_car_data(self, ad) -> Optional[Dict]:
        """
        Extract car information from a single ad element

        Args:
            ad: BeautifulSoup element containing car ad

        Returns:
            Dictionary with car data or None if extraction fails
        """
        try:
            car_name = ad.select_one("a.car-name h3").text.strip()
            city = ad.select_one("ul.search-vehicle-info li").text.strip()
            price = ad.select_one("div.price-details").text.strip()

            detail_items = [li.text.strip() for li in ad.select("ul.search-vehicle-info-2 li")]
            details = " | ".join(detail_items)

            return {
                "Car Name": car_name,
                "City": city,
                "Details": details,
                "Price": price,
            }
        except AttributeError as e:
            logger.warning(f"Failed to extract car data: {e}")
            return None

    def scrape_page(self, page_num: int = 1) -> List[Dict]:
        """
        Scrape all car listings from a single page

        Args:
            page_num: Page number to scrape

        Returns:
            List of car data dictionaries
        """
        soup = self.fetch_page(page_num)
        if not soup:
            return []

        ads = soup.select("div.well.search-list.ad-container")
        cars = []

        for ad in ads:
            car_data = self.extract_car_data(ad)
            if car_data:
                cars.append(car_data)

        logger.info(f"Scraped {len(cars)} cars from page {page_num}")
        return cars

    def scrape_multiple_pages(self, num_pages: int = 1, delay: float = 1.0) -> pd.DataFrame:
        """
        Scrape multiple pages with rate limiting

        Args:
            num_pages: Number of pages to scrape
            delay: Delay between requests in seconds

        Returns:
            DataFrame with all scraped car data
        """
        self.all_cars = []

        for page in range(1, num_pages + 1):
            logger.info(f"Scraping page {page}/{num_pages}")
            cars = self.scrape_page(page)
            self.all_cars.extend(cars)

            if page < num_pages:
                time.sleep(delay)

        logger.info(f"Total cars scraped: {len(self.all_cars)}")
        return pd.DataFrame(self.all_cars)

    def save_to_csv(self, filename: str = "pak_cars.csv") -> None:
        """
        Save scraped data to CSV file

        Args:
            filename: Output CSV filename
        """
        if not self.all_cars:
            logger.warning("No data to save")
            return

        df = pd.DataFrame(self.all_cars)
        df.to_csv(filename, index=False)
        logger.info(f"Data saved to {filename}")


if __name__ == "__main__":
    scraper = PakWheelsScraper(city="karachi")
    df = scraper.scrape_multiple_pages(num_pages=1, delay=1.0)
    scraper.save_to_csv("../../data/raw/pak_cars.csv")
    print(f"Scraping complete! {len(df)} cars extracted.")

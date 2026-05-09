"""
Data Cleaning and Transformation Module
Cleans and structures scraped PakWheels data
"""

import pandas as pd
import numpy as np
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataCleaner:
    """Clean and transform scraped car data"""

    def __init__(self, df: pd.DataFrame):
        """
        Initialize cleaner with DataFrame

        Args:
            df: Raw scraped data
        """
        self.df = df.copy()

    def clean_city(self) -> None:
        """Strip whitespace from city names"""
        if "City" in self.df.columns:
            self.df["City"] = self.df["City"].str.strip()
            logger.info("City column cleaned")

    def split_details(self) -> None:
        """Split Details column into separate fields"""
        if "Details" not in self.df.columns:
            logger.warning("Details column not found")
            return

        details_split = self.df["Details"].str.split("|", expand=True)

        if details_split.shape[1] >= 6:
            self.df[["Year", "KM", "Fuel", "CC", "Transmission", "Grade"]] = (
                details_split.iloc[:, :6].apply(lambda col: col.str.strip())
            )
            logger.info("Details column split successfully")
        else:
            logger.warning("Details column format unexpected")

    def clean_numeric_field(self, column: str, unit: str = "") -> None:
        """
        Clean numeric fields by removing units and commas

        Args:
            column: Column name to clean
            unit: Unit to remove (e.g., 'km', 'cc')
        """
        if column not in self.df.columns:
            return

        self.df[column] = (
            self.df[column]
            .astype(str)
            .str.replace(unit, "", regex=False)
            .str.replace(",", "")
            .str.strip()
        )
        self.df[column] = pd.to_numeric(self.df[column], errors="coerce")
        logger.info(f"{column} column cleaned")

    def clean_price(self) -> None:
        """Convert price strings to numeric values"""
        if "Price" not in self.df.columns:
            return

        def parse_price(price):
            if pd.isna(price):
                return np.nan

            p = str(price).lower().replace("pkr", "").strip()

            if "crore" in p:
                value = p.replace("crore", "").strip()
                return float(value) * 10000000

            if "lacs" in p or "lac" in p:
                value = (
                    p.replace("lacs", "")
                    .replace("lac", "")
                    .replace(",", "")
                    .strip()
                )
                return float(value) * 100000

            return float(p.replace(",", "").strip())

        self.df["Price"] = self.df["Price"].apply(parse_price)
        logger.info("Price column cleaned")

    def add_brand_column(self) -> None:
        """Extract brand from car name"""
        if "Car Name" in self.df.columns:
            self.df["Brand"] = self.df["Car Name"].str.split().str[0]
            logger.info("Brand column added")

    def remove_duplicates(self) -> None:
        """Remove duplicate entries"""
        initial_count = len(self.df)
        self.df.drop_duplicates(inplace=True)
        removed = initial_count - len(self.df)
        if removed > 0:
            logger.info(f"Removed {removed} duplicate rows")

    def handle_missing_values(self) -> None:
        """Handle missing values appropriately"""
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        self.df[numeric_cols] = self.df[numeric_cols].fillna(0)
        logger.info("Missing values handled")

    def clean_all(self) -> pd.DataFrame:
        """
        Execute full cleaning pipeline

        Returns:
            Cleaned DataFrame
        """
        logger.info("Starting data cleaning pipeline")

        self.clean_city()
        self.split_details()
        self.clean_numeric_field("Year")
        self.clean_numeric_field("KM", "km")
        self.clean_numeric_field("CC", "cc")
        self.clean_price()
        self.add_brand_column()
        self.remove_duplicates()
        self.handle_missing_values()

        logger.info("Data cleaning complete")
        return self.df

    def save_cleaned_data(self, filename: str = "pak_cars_clean.csv") -> None:
        """
        Save cleaned data to CSV

        Args:
            filename: Output filename
        """
        self.df.to_csv(filename, index=False)
        logger.info(f"Cleaned data saved to {filename}")


if __name__ == "__main__":
    df = pd.read_csv("../../data/raw/pak_cars.csv")
    cleaner = DataCleaner(df)
    cleaned_df = cleaner.clean_all()
    cleaner.save_cleaned_data("../../data/processed/pak_cars_clean.csv")
    print(f"Cleaning complete! {len(cleaned_df)} records processed.")

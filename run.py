#!/usr/bin/env python3
"""
Main entry point for PakWheels Data Scraper
Run scraping and data cleaning pipeline
"""

import argparse
import logging
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from scraper.pakwheels_scraper import PakWheelsScraper
from utils.data_cleaner import DataCleaner
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(
        description="PakWheels Data Scraper - Extract and analyze car listings"
    )
    parser.add_argument(
        "--city",
        type=str,
        default="karachi",
        help="City to scrape (default: karachi)"
    )
    parser.add_argument(
        "--pages",
        type=int,
        default=5,
        help="Number of pages to scrape (default: 5)"
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Delay between requests in seconds (default: 1.0)"
    )
    parser.add_argument(
        "--skip-scrape",
        action="store_true",
        help="Skip scraping and only clean existing data"
    )
    parser.add_argument(
        "--skip-clean",
        action="store_true",
        help="Skip cleaning and only scrape data"
    )

    args = parser.parse_args()

    # Setup paths
    base_dir = Path(__file__).parent
    raw_data_dir = base_dir / "data" / "raw"
    processed_data_dir = base_dir / "data" / "processed"

    # Create directories if they don't exist
    raw_data_dir.mkdir(parents=True, exist_ok=True)
    processed_data_dir.mkdir(parents=True, exist_ok=True)

    raw_file = raw_data_dir / "pak_cars.csv"
    clean_file = processed_data_dir / "pak_cars_clean.csv"

    # Step 1: Scrape data
    if not args.skip_scrape:
        logger.info(f"Starting scraping for {args.city}...")
        logger.info(f"Pages: {args.pages}, Delay: {args.delay}s")

        scraper = PakWheelsScraper(city=args.city)
        df = scraper.scrape_multiple_pages(num_pages=args.pages, delay=args.delay)
        scraper.save_to_csv(str(raw_file))

        logger.info(f"✓ Scraped {len(df)} cars successfully")
        logger.info(f"✓ Raw data saved to {raw_file}")
    else:
        logger.info("Skipping scraping step")

    # Step 2: Clean data
    if not args.skip_clean:
        if not raw_file.exists():
            logger.error(f"Raw data file not found: {raw_file}")
            logger.error("Run without --skip-scrape first")
            return 1

        logger.info("Starting data cleaning...")

        df = pd.read_csv(raw_file)
        cleaner = DataCleaner(df)
        cleaned_df = cleaner.clean_all()
        cleaner.save_cleaned_data(str(clean_file))

        logger.info(f"✓ Cleaned {len(cleaned_df)} records")
        logger.info(f"✓ Clean data saved to {clean_file}")

        # Show summary
        logger.info("\n" + "="*50)
        logger.info("DATA SUMMARY")
        logger.info("="*50)
        logger.info(f"Total Records: {len(cleaned_df)}")
        logger.info(f"Brands: {cleaned_df['Brand'].nunique()}")
        logger.info(f"Average Price: PKR {cleaned_df['Price'].mean():,.0f}")
        logger.info(f"Year Range: {int(cleaned_df['Year'].min())} - {int(cleaned_df['Year'].max())}")
        logger.info("="*50)
    else:
        logger.info("Skipping cleaning step")

    logger.info("\n✓ Pipeline complete!")
    logger.info(f"\nTo view the dashboard, run:")
    logger.info(f"  streamlit run src/dashboard/app.py")

    return 0


if __name__ == "__main__":
    sys.exit(main())

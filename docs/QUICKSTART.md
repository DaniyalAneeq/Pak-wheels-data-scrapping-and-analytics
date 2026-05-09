# PakWheels Data Scraper - Quick Start Guide

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/pak-wheels-data-scrapping.git
cd pak-wheels-data-scrapping
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Option 1: Using the Main Script (Recommended)

Run the complete pipeline (scrape + clean):
```bash
python run.py --city karachi --pages 5
```

Available options:
- `--city`: City to scrape (default: karachi)
- `--pages`: Number of pages (default: 5)
- `--delay`: Delay between requests in seconds (default: 1.0)
- `--skip-scrape`: Skip scraping, only clean existing data
- `--skip-clean`: Skip cleaning, only scrape data

Examples:
```bash
# Scrape 10 pages from Lahore with 2 second delay
python run.py --city lahore --pages 10 --delay 2.0

# Only clean existing data
python run.py --skip-scrape

# Only scrape without cleaning
python run.py --skip-clean --pages 3
```

### Option 2: Using Individual Modules

**Scrape data:**
```python
from src.scraper.pakwheels_scraper import PakWheelsScraper

scraper = PakWheelsScraper(city="karachi")
df = scraper.scrape_multiple_pages(num_pages=5, delay=1.0)
scraper.save_to_csv("data/raw/pak_cars.csv")
```

**Clean data:**
```python
from src.utils.data_cleaner import DataCleaner
import pandas as pd

df = pd.read_csv("data/raw/pak_cars.csv")
cleaner = DataCleaner(df)
cleaned_df = cleaner.clean_all()
cleaner.save_cleaned_data("data/processed/pak_cars_clean.csv")
```

### Option 3: Using Jupyter Notebooks

Open the notebooks for interactive exploration:
```bash
jupyter notebook notebooks/dataExtraction.ipynb
```

## Launch Dashboard

After scraping and cleaning data:
```bash
streamlit run src/dashboard/app.py
```

The dashboard will open at `http://localhost:8501`

## Troubleshooting

### Issue: Module not found
**Solution:** Make sure you're in the project root directory and virtual environment is activated.

### Issue: No data file found
**Solution:** Run the scraper first: `python run.py`

### Issue: Connection timeout
**Solution:** Check internet connection and increase delay: `python run.py --delay 2.0`

## Next Steps

1. Explore the data in the dashboard
2. Modify scraping parameters for more data
3. Customize visualizations in `src/dashboard/app.py`
4. Add your own analysis in Jupyter notebooks

## Support

For issues and questions, please open an issue on GitHub.

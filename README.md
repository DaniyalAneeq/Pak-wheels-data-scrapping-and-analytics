# 🚗 PakWheels Data Scraper & Analytics

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A production-grade web scraping and data analytics solution for extracting vehicle listings from PakWheels, Pakistan's largest automotive marketplace. Features automated data extraction, cleaning pipelines, and interactive visualizations.

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Data Schema](#-data-schema)
- [Dashboard](#-dashboard)
- [Development](#-development)
- [Contributing](#-contributing)
- [Legal & Ethics](#-legal--ethics)
- [License](#-license)

## ✨ Features

### Web Scraping
- 🔄 Automated data extraction from PakWheels listings
- 📄 Multi-page scraping with rate limiting
- 🛡️ Robust error handling and retry logic
- 📊 Structured data extraction (price, year, fuel type, transmission, etc.)

### Data Processing
- 🧹 Automated data cleaning and transformation
- 🔢 Price normalization (handles lacs/crore formats)
- 📈 Missing value handling
- 🏷️ Brand extraction and categorization

### Analytics Dashboard
- 📊 Interactive Streamlit dashboard
- 📉 Real-time data filtering
- 🎨 Multiple visualization types (bar charts, scatter plots, pie charts)
- 🔍 Market insights and trend analysis

### Production Features
- 🐍 Modular Python architecture
- 📦 Package management with setuptools
- 🧪 Test-ready structure
- 📝 Comprehensive logging
- ⚙️ Environment-based configuration

## 🏗️ Architecture

```
┌─────────────────┐
│  PakWheels.com  │
│    Website      │
└────────┬────────┘
         │ HTTP Requests
         ▼
┌─────────────────┐
│  Web Scraper    │ ← BeautifulSoup + Requests
│  (pakwheels_    │
│   scraper.py)   │
└────────┬────────┘
         │ Raw Data
         ▼
┌─────────────────┐
│  Data Cleaner   │ ← Pandas + NumPy
│  (data_cleaner  │
│   .py)          │
└────────┬────────┘
         │ Cleaned Data
         ▼
┌─────────────────┐
│  CSV Storage    │
│  (data/         │
│   processed/)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Streamlit      │ ← Plotly + Matplotlib
│  Dashboard      │
│  (app.py)       │
└─────────────────┘
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (for cloning)

### Clone Repository

```bash
git clone https://github.com/yourusername/pak-wheels-data-scrapping.git
cd pak-wheels-data-scrapping
```

### Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configuration

Copy the example environment file and configure:

```bash
cp .env.example .env
```

Edit `.env` with your settings:
```env
SCRAPE_CITY=karachi
SCRAPE_PAGES=5
SCRAPE_DELAY=1.0
```

## ⚡ Quick Start

### 1. Scrape Data

```python
from src.scraper.pakwheels_scraper import PakWheelsScraper

# Initialize scraper
scraper = PakWheelsScraper(city="karachi")

# Scrape 5 pages with 1 second delay
df = scraper.scrape_multiple_pages(num_pages=5, delay=1.0)

# Save to CSV
scraper.save_to_csv("data/raw/pak_cars.csv")
```

### 2. Clean Data

```python
from src.utils.data_cleaner import DataCleaner
import pandas as pd

# Load raw data
df = pd.read_csv("data/raw/pak_cars.csv")

# Clean data
cleaner = DataCleaner(df)
cleaned_df = cleaner.clean_all()

# Save cleaned data
cleaner.save_cleaned_data("data/processed/pak_cars_clean.csv")
```

### 3. Launch Dashboard

```bash
streamlit run src/dashboard/app.py
```

Visit `http://localhost:8501` in your browser.

## 📖 Usage

### Command Line Scraping

```bash
# Scrape from specific city
python -m src.scraper.pakwheels_scraper --city karachi --pages 10

# With custom delay
python -m src.scraper.pakwheels_scraper --city lahore --pages 5 --delay 2.0
```

### Programmatic Usage

```python
from src.scraper.pakwheels_scraper import PakWheelsScraper
from src.utils.data_cleaner import DataCleaner

# Scrape
scraper = PakWheelsScraper(city="islamabad")
raw_data = scraper.scrape_multiple_pages(num_pages=3)

# Clean
cleaner = DataCleaner(raw_data)
clean_data = cleaner.clean_all()

# Analyze
print(clean_data.describe())
print(clean_data.groupby("Brand")["Price"].mean())
```

## 📁 Project Structure

```
pak-wheels-data-scrapping/
├── .github/
│   └── workflows/          # CI/CD workflows
├── config/                 # Configuration files
├── data/
│   ├── raw/               # Raw scraped data
│   └── processed/         # Cleaned data
├── docs/                  # Documentation
├── notebooks/             # Jupyter notebooks
│   ├── app.ipynb         # Dashboard development
│   └── dataExtraction.ipynb  # Scraping experiments
├── src/
│   ├── dashboard/
│   │   └── app.py        # Streamlit dashboard
│   ├── scraper/
│   │   └── pakwheels_scraper.py  # Web scraper
│   └── utils/
│       └── data_cleaner.py       # Data cleaning
├── tests/                 # Unit tests
├── .env.example          # Environment template
├── .gitignore           # Git ignore rules
├── LICENSE              # MIT License
├── README.md            # This file
├── requirements.txt     # Dependencies
└── setup.py            # Package setup
```

## 📊 Data Schema

### Raw Data Fields

| Column | Type | Description |
|--------|------|-------------|
| Car Name | String | Full vehicle name and model |
| City | String | Location of the vehicle |
| Details | String | Pipe-separated details |
| Price | String | Price in PKR (lacs/crore format) |

### Processed Data Fields

| Column | Type | Description |
|--------|------|-------------|
| Car Name | String | Full vehicle name |
| Brand | String | Manufacturer (extracted) |
| City | String | Location |
| Year | Integer | Manufacturing year |
| KM | Float | Kilometers driven |
| Fuel | String | Fuel type (Petrol/Diesel/CNG/Hybrid/LPG) |
| CC | Float | Engine capacity |
| Transmission | String | Manual or Automatic |
| Grade | String | Vehicle grade (if available) |
| Price | Float | Price in PKR (numeric) |

## 📈 Dashboard

The interactive dashboard provides:

### Visualizations

1. **Top 10 Car Brands** - Bar chart showing most listed brands
2. **Average Price by Brand** - Price comparison across manufacturers
3. **Fuel Type Distribution** - Pie chart of fuel preferences
4. **Transmission Analysis** - Manual vs Automatic breakdown
5. **Year vs Price Scatter** - Price trends over vehicle years

### Filters

- City selection
- Fuel type filter
- Year range slider
- Dynamic data updates

### Screenshots

![Dashboard Preview](docs/dashboard-preview.png)

## 🛠️ Development

### Setup Development Environment

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/

# Format code
black src/

# Lint code
flake8 src/
pylint src/
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_scraper.py
```

### Code Style

This project follows:
- **PEP 8** style guide
- **Black** code formatter
- **Type hints** for function signatures
- **Docstrings** for all public functions

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Guidelines

- Write tests for new features
- Update documentation
- Follow existing code style
- Add descriptive commit messages

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## ⚖️ Legal & Ethics

### Ethical Web Scraping

This project follows ethical scraping practices:

- ✅ Respects `robots.txt` guidelines
- ✅ Implements rate limiting (1-2 second delays)
- ✅ Uses appropriate User-Agent headers
- ✅ Avoids server overload
- ✅ Educational and research purposes only

### Disclaimer

- This project is for **educational purposes only**
- Always review and comply with website Terms of Service
- PakWheels data is property of PakWheels.com
- No commercial use of scraped data
- Users are responsible for their own usage

### Legal Compliance

Before using this scraper:
1. Review PakWheels Terms of Service
2. Ensure compliance with local data protection laws
3. Use responsibly and ethically
4. Do not overload servers

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [PakWheels](https://www.pakwheels.com/) - Data source
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - HTML parsing
- [Streamlit](https://streamlit.io/) - Dashboard framework
- [Pandas](https://pandas.pydata.org/) - Data manipulation

## 📞 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter) - your.email@example.com

Project Link: [https://github.com/yourusername/pak-wheels-data-scrapping](https://github.com/yourusername/pak-wheels-data-scrapping)

## 🗺️ Roadmap

- [ ] Add support for multiple cities
- [ ] Implement price prediction model
- [ ] Add email alerts for price drops
- [ ] Create REST API
- [ ] Add Docker support
- [ ] Implement scheduled scraping
- [ ] Add more visualization types
- [ ] Export to multiple formats (Excel, JSON)

## 📚 Resources

- [Documentation](docs/)
- [API Reference](docs/api.md)
- [Troubleshooting Guide](docs/troubleshooting.md)
- [FAQ](docs/faq.md)

---

**⭐ If you find this project useful, please consider giving it a star!**

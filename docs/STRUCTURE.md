# PakWheels Data Scraper - Project Structure

## Complete Directory Tree

```
pak-wheels-data-scrapping/
│
├── .github/
│   └── workflows/
│       └── ci.yml                 # GitHub Actions CI/CD pipeline
│
├── config/                        # Configuration files (future use)
│
├── data/
│   ├── raw/                       # Raw scraped data
│   │   └── .gitkeep
│   └── processed/                 # Cleaned data
│       └── .gitkeep
│
├── docs/                          # Documentation
│   ├── API.md                     # API reference
│   ├── QUICKSTART.md              # Quick start guide
│   └── STRUCTURE.md               # This file
│
├── notebooks/                     # Jupyter notebooks
│   ├── app.ipynb                  # Dashboard development
│   └── dataExtraction.ipynb       # Scraping experiments
│
├── src/                           # Source code
│   ├── __init__.py
│   │
│   ├── dashboard/                 # Streamlit dashboard
│   │   ├── __init__.py
│   │   └── app.py                 # Main dashboard application
│   │
│   ├── scraper/                   # Web scraping modules
│   │   ├── __init__.py
│   │   └── pakwheels_scraper.py   # PakWheels scraper class
│   │
│   └── utils/                     # Utility modules
│       ├── __init__.py
│       └── data_cleaner.py        # Data cleaning pipeline
│
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── conftest.py                # Pytest configuration & fixtures
│   ├── test_scraper.py            # Scraper tests
│   └── test_data_cleaner.py       # Data cleaner tests
│
├── .env.example                   # Environment variables template
├── .flake8                        # Flake8 linter configuration
├── .gitignore                     # Git ignore rules
├── CONTRIBUTING.md                # Contribution guidelines
├── LICENSE                        # MIT License
├── pytest.ini                     # Pytest configuration
├── README.md                      # Main documentation
├── requirements.txt               # Python dependencies
├── run.py                         # Main entry point script
├── setup.cfg                      # Tool configurations
└── setup.py                       # Package setup file
```

## Module Descriptions

### Source Code (`src/`)

#### `scraper/pakwheels_scraper.py`
- Main web scraping class
- Handles HTTP requests and HTML parsing
- Implements rate limiting and error handling
- Extracts structured data from listings

#### `utils/data_cleaner.py`
- Data cleaning and transformation pipeline
- Price normalization (lacs/crore to numeric)
- Missing value handling
- Brand extraction and categorization

#### `dashboard/app.py`
- Interactive Streamlit dashboard
- Multiple visualization types
- Real-time filtering capabilities
- Responsive layout

### Tests (`tests/`)

- Unit tests for all modules
- Integration tests for pipeline
- Fixtures for sample data
- Coverage reporting configured

### Documentation (`docs/`)

- **API.md**: Complete API reference
- **QUICKSTART.md**: Getting started guide
- **STRUCTURE.md**: Project structure overview

### Configuration Files

- **requirements.txt**: Python package dependencies
- **setup.py**: Package installation configuration
- **pytest.ini**: Test runner configuration
- **.flake8**: Code linting rules
- **setup.cfg**: Tool configurations (mypy, isort, etc.)
- **.env.example**: Environment variable template

## Data Flow

```
1. Web Scraping
   └─> PakWheelsScraper.scrape_multiple_pages()
       └─> data/raw/pak_cars.csv

2. Data Cleaning
   └─> DataCleaner.clean_all()
       └─> data/processed/pak_cars_clean.csv

3. Visualization
   └─> Streamlit Dashboard (app.py)
       └─> Interactive charts and filters
```

## Key Features

### Production-Ready
- ✓ Modular architecture
- ✓ Comprehensive testing
- ✓ CI/CD pipeline
- ✓ Type hints and docstrings
- ✓ Logging and error handling

### Developer-Friendly
- ✓ Virtual environment support
- ✓ Code formatting (Black)
- ✓ Linting (Flake8)
- ✓ Testing (Pytest)
- ✓ Documentation

### Deployment-Ready
- ✓ Package configuration
- ✓ Environment variables
- ✓ Git workflow
- ✓ License and contributing guidelines

## Usage Patterns

### Quick Start
```bash
python run.py --city karachi --pages 5
streamlit run src/dashboard/app.py
```

### Development
```bash
pytest tests/
black src/
flake8 src/
```

### Package Installation
```bash
pip install -e .
```

## Next Steps

1. Customize scraping parameters in `.env`
2. Add more cities or data sources
3. Extend visualizations in dashboard
4. Add predictive models
5. Deploy to cloud platform

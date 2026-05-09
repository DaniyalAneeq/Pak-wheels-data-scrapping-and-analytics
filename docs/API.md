# API Reference

## Scraper Module

### `PakWheelsScraper`

Main class for scraping PakWheels listings.

#### Constructor

```python
PakWheelsScraper(city: str = "karachi", headers: Optional[Dict] = None)
```

**Parameters:**
- `city` (str): City to search for cars. Default: "karachi"
- `headers` (dict, optional): Custom HTTP headers for requests

**Example:**
```python
scraper = PakWheelsScraper(city="lahore")
```

#### Methods

##### `scrape_page(page_num: int = 1) -> List[Dict]`

Scrape a single page of listings.

**Parameters:**
- `page_num` (int): Page number to scrape

**Returns:**
- List of dictionaries containing car data

**Example:**
```python
cars = scraper.scrape_page(1)
```

##### `scrape_multiple_pages(num_pages: int = 1, delay: float = 1.0) -> pd.DataFrame`

Scrape multiple pages with rate limiting.

**Parameters:**
- `num_pages` (int): Number of pages to scrape
- `delay` (float): Delay between requests in seconds

**Returns:**
- pandas DataFrame with all scraped data

**Example:**
```python
df = scraper.scrape_multiple_pages(num_pages=5, delay=1.5)
```

##### `save_to_csv(filename: str = "pak_cars.csv") -> None`

Save scraped data to CSV file.

**Parameters:**
- `filename` (str): Output CSV filename

**Example:**
```python
scraper.save_to_csv("data/raw/cars.csv")
```

---

## Data Cleaner Module

### `DataCleaner`

Class for cleaning and transforming scraped data.

#### Constructor

```python
DataCleaner(df: pd.DataFrame)
```

**Parameters:**
- `df` (pd.DataFrame): Raw scraped data

**Example:**
```python
cleaner = DataCleaner(raw_df)
```

#### Methods

##### `clean_all() -> pd.DataFrame`

Execute complete cleaning pipeline.

**Returns:**
- Cleaned pandas DataFrame

**Example:**
```python
cleaned_df = cleaner.clean_all()
```

##### `clean_city() -> None`

Strip whitespace from city names.

##### `split_details() -> None`

Split Details column into separate fields (Year, KM, Fuel, CC, Transmission, Grade).

##### `clean_numeric_field(column: str, unit: str = "") -> None`

Clean numeric fields by removing units and commas.

**Parameters:**
- `column` (str): Column name to clean
- `unit` (str): Unit to remove (e.g., 'km', 'cc')

##### `clean_price() -> None`

Convert price strings (lacs/crore) to numeric values.

##### `add_brand_column() -> None`

Extract brand from car name.

##### `remove_duplicates() -> None`

Remove duplicate entries.

##### `handle_missing_values() -> None`

Handle missing values appropriately.

##### `save_cleaned_data(filename: str = "pak_cars_clean.csv") -> None`

Save cleaned data to CSV.

**Parameters:**
- `filename` (str): Output filename

---

## Data Schema

### Raw Data

| Field | Type | Description |
|-------|------|-------------|
| Car Name | str | Full vehicle name |
| City | str | Location |
| Details | str | Pipe-separated details |
| Price | str | Price string (lacs/crore) |

### Cleaned Data

| Field | Type | Description |
|-------|------|-------------|
| Car Name | str | Full vehicle name |
| Brand | str | Manufacturer |
| City | str | Location |
| Year | int | Manufacturing year |
| KM | float | Kilometers driven |
| Fuel | str | Fuel type |
| CC | float | Engine capacity |
| Transmission | str | Manual/Automatic |
| Grade | str | Vehicle grade |
| Price | float | Price in PKR |

---

## Examples

### Complete Pipeline

```python
from src.scraper.pakwheels_scraper import PakWheelsScraper
from src.utils.data_cleaner import DataCleaner

# Scrape
scraper = PakWheelsScraper(city="karachi")
raw_df = scraper.scrape_multiple_pages(num_pages=5, delay=1.0)
scraper.save_to_csv("data/raw/pak_cars.csv")

# Clean
cleaner = DataCleaner(raw_df)
clean_df = cleaner.clean_all()
cleaner.save_cleaned_data("data/processed/pak_cars_clean.csv")

# Analyze
print(clean_df.groupby("Brand")["Price"].mean().sort_values(ascending=False))
```

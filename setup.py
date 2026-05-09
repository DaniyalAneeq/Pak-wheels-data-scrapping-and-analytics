"""Setup configuration for PakWheels Data Scraper"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pakwheels-scraper",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Web scraping and analysis tool for PakWheels automotive marketplace",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/pak-wheels-data-scrapping",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "pandas>=2.0.0",
        "numpy>=1.24.0",
        "streamlit>=1.32.0",
        "plotly>=5.18.0",
        "matplotlib>=3.8.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "black>=23.0.0",
            "flake8>=6.1.0",
            "pylint>=3.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "pakwheels-scrape=scraper.pakwheels_scraper:main",
            "pakwheels-dashboard=dashboard.app:main",
        ],
    },
)

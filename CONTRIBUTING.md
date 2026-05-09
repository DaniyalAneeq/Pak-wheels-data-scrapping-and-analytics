# Contributing to PakWheels Data Scraper

Thank you for considering contributing to this project! We welcome contributions from the community.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version)
- Screenshots if applicable

### Suggesting Features

Feature requests are welcome! Please:
- Check if the feature already exists
- Clearly describe the feature and its benefits
- Provide use cases

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/pak-wheels-data-scrapping.git
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clean, readable code
   - Follow PEP 8 style guidelines
   - Add docstrings to functions
   - Include type hints

4. **Test your changes**
   ```bash
   pytest tests/
   ```

5. **Format your code**
   ```bash
   black src/
   flake8 src/
   ```

6. **Commit your changes**
   ```bash
   git commit -m "Add: brief description of changes"
   ```

7. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

8. **Open a Pull Request**
   - Provide a clear title and description
   - Reference any related issues
   - Explain what changes you made and why

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/pak-wheels-data-scrapping.git
cd pak-wheels-data-scrapping

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e ".[dev]"

# Run tests
pytest
```

## Coding Standards

### Python Style
- Follow PEP 8
- Use Black for formatting
- Maximum line length: 88 characters
- Use meaningful variable names

### Documentation
- Add docstrings to all public functions
- Use Google-style docstrings
- Update README if adding features

### Testing
- Write tests for new features
- Maintain test coverage above 80%
- Test edge cases

### Commit Messages
Use conventional commit format:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Maintenance tasks

Example:
```
feat: add support for multiple cities in scraper

- Added city parameter to scraper class
- Updated documentation
- Added tests for new functionality
```

## Project Structure

When adding new features:
- Scrapers go in `src/scraper/`
- Utilities go in `src/utils/`
- Dashboard components go in `src/dashboard/`
- Tests mirror the src structure in `tests/`

## Questions?

Feel free to open an issue for any questions or clarifications.

Thank you for contributing! 🎉

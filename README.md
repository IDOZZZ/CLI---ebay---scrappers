# eBay Scraper Project

## Features
- Scrape eBay products
- CLI with Typer
- Web API with FastAPI
- Export to CSV / Excel
- Interactive terminal with progress bars and colors

## CLI Usage
```bash
# Search products
python cli/main.py search "iphone 14" --limit 20

# Export data
python cli/main.py export --format excel --output products.xlsx

# Get product detail
python cli/main.py product --item-number 123456789

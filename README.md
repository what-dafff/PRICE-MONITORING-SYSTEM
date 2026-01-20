# Price Monitoring System - Iligan City

A comprehensive system for monitoring and analyzing prices of basic necessities across multiple stores in Iligan City.

## Features

### 📊 Four Main Outputs

1. **Comparative Price Analysis** - Track price changes per store per commodity with increase/decrease indicators
2. **Graphical Visualizations** - Visual price trend charts per product per municipality
3. **Prevailing Price Calculation** - Generate monthly prevailing prices (handles zero values)
4. **Top Products Identification** - Identify top 5 products with highest/lowest prices

### ⏰ Additional Features

- **Data Submission Reminders** - Automated reminders for timely data collection
- **Multiple Report Formats** - Text reports and Excel exports
- **Comprehensive Visualizations** - Charts and graphs for all analyses
- **Flexible Data Management** - Easy data entry and bulk import

## Installation

### Requirements

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Install Python packages:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Verify installation:**
   ```bash
   python --version
   ```

## Quick Start

### 1. Run the Application

```bash
python main.py
```

### 2. Create Sample Data (First Time)

When you first run the system:
- Select option **14** from the main menu
- This creates sample data for the last 3 months
- Includes 10 products across 5 stores

### 3. Generate Your First Report

- Select option **5** "Generate monthly report"
- Enter the year (e.g., 2026)
- Enter the month (e.g., 1)
- Choose whether to generate visualizations

## Usage Guide

### Data Management

#### Load Existing Data
```
Menu Option: 1
```
Loads price data from `price_data.csv`

#### Add Single Record
```
Menu Option: 2
```
Manually add one price record:
- Date (YYYY-MM-DD)
- Store name
- Product name
- Category
- Price
- Unit (kg, liter, dozen, etc.)
- Municipality

#### Import Bulk Data
```
Menu Option: 3
```
Import data from CSV file with columns:
- date
- store_name
- product_name
- category
- price
- unit
- municipality

### Reports and Analysis

#### Generate Complete Monthly Report
```
Menu Option: 5
```
Generates comprehensive report including:
- Summary statistics
- Comparative price analysis (Output 1)
- Prevailing prices (Output 3)
- Top 5 highest priced products (Output 4a)
- Top 5 lowest priced products (Output 4b)
- Top 5 products with highest increase (Output 4c)
- Top 5 products with highest decrease (Output 4d)

Reports are saved in the `reports/` folder.

#### Export to Excel
```
Menu Option: 15
```
Creates Excel file with multiple sheets:
- Summary
- Comparative Analysis
- Prevailing Prices
- Top Highest Prices
- Top Lowest Prices
- Top Increases
- Top Decreases

### Visualizations

#### Generate Price Trend Chart (Output 2)
```
Menu Option: 9
```
Creates line chart showing price trends over time for a specific product.

#### Generate Store Comparison
```
Menu Option: 10
```
Creates bar chart comparing prices across stores for a specific product.

#### Generate All Visualizations
```
Menu Option: 11
```
Creates all relevant charts for a given month:
- Monthly comparison
- Prevailing prices
- Top products
- Price trends for key products

Visualizations are saved in the `visualizations/` folder as PNG files.

### Data Submission Reminders

#### Check Reminders
```
Menu Option: 12
```
Displays comprehensive reminder report:
- Next submission date
- Days until deadline
- Upcoming reminder dates
- Submission requirements

#### View Submission Calendar
```
Menu Option: 13
```
Shows calendar view with submission dates highlighted.

## Configuration

Edit [config.py](config.py) to customize:

### Location Settings
```python
CITY = "Iligan City"
COVERAGE_AREAS = ["Iligan City"]
```

### Reminder Settings
```python
SUBMISSION_DAY = 25  # Day of month for data submission
REMINDER_DAYS_BEFORE = [7, 3, 1]  # Send reminders N days before
```

### Analysis Settings
```python
TOP_PRODUCTS_COUNT = 5  # Number of top products to identify
PREVAILING_PRICE_METHOD = "median"  # Options: "mean", "median", "mode"
```

### Product Categories
```python
PRODUCT_CATEGORIES = [
    "Rice", "Fish", "Meat", "Vegetables", 
    "Fruits", "Eggs", "Cooking Oil", 
    "Sugar", "Salt", "Flour"
]
```

## Data Format

### CSV Structure

Your data file should have these columns:

| Column | Description | Example |
|--------|-------------|---------|
| date | Date of price collection | 2026-01-15 |
| store_name | Name of the store | Gaisano Mall |
| product_name | Name of the product | NFA Rice |
| category | Product category | Rice |
| price | Price in PHP | 45.50 |
| unit | Unit of measurement | kg |
| municipality | Location | Iligan City |

### Sample CSV Entry
```csv
date,store_name,product_name,category,price,unit,municipality
2026-01-15,Gaisano Mall,NFA Rice,Rice,45.50,kg,Iligan City
2026-01-15,SM City Iligan,NFA Rice,Rice,44.00,kg,Iligan City
```

## Output Files

### Reports
Location: `reports/` folder

- **Text Reports**: `monthly_report_YYYY_MM_YYYYMMDD_HHMMSS.txt`
- **Excel Reports**: `price_analysis_YYYY_MM_YYYYMMDD_HHMMSS.xlsx`

### Visualizations
Location: `visualizations/` folder

- **Trend Charts**: `trend_ProductName_MunicipalityName_YYYYMMDD.png`
- **Store Comparisons**: `store_comparison_ProductName_YYYYMM_YYYYMMDD.png`
- **Top Products**: `top_products_highest_YYYYMM_YYYYMMDD.png`
- **Monthly Comparisons**: `monthly_comparison_YYYYMM_YYYYMMDD.png`
- **Prevailing Prices**: `prevailing_prices_YYYYMM_YYYYMMDD.png`

## Understanding the Outputs

### Output 1: Comparative Price Analysis
Shows for each store and product:
- Previous month's price
- Current month's price
- Price change (in PHP)
- Percent change
- Status (Increase/Decrease/No Change)

### Output 2: Graphical Visualization
Line charts showing:
- Price trends over multiple months
- Average prices per period
- Visual indicators of price movements

### Output 3: Prevailing Prices
Monthly prevailing price calculated using:
- **Median** (default): Middle value, resistant to outliers
- **Mean**: Average of all prices
- **Mode**: Most frequently occurring price

Zero values are automatically excluded from calculations.

### Output 4: Top Products Identification
Four separate rankings:
- Top 5 highest priced products
- Top 5 lowest priced products
- Top 5 products with highest price increase
- Top 5 products with highest price decrease

## Troubleshooting

### Common Issues

**"No data available"**
- Ensure you've loaded data (Option 1) or created sample data (Option 14)
- Check that data exists for the specified year/month

**"Error loading data"**
- Verify CSV file format matches the required structure
- Check for missing columns or incorrect date formats

**Charts not displaying**
- Ensure matplotlib is properly installed
- Check that the `visualizations/` folder exists and is writable

**Import errors**
- Run: `pip install -r requirements.txt` again
- Ensure all dependencies are installed

## System Requirements

- **Python**: 3.8 or higher
- **RAM**: 2GB minimum
- **Storage**: 100MB for application and data
- **OS**: Windows, macOS, or Linux

## Support

For issues or questions about the Price Monitoring System:
1. Check this README file
2. Review the configuration in [config.py](config.py)
3. Examine sample data structure

## Version History

**Version 1.0.0** (January 2026)
- Initial release
- All four main outputs implemented
- Data submission reminder system
- Comprehensive visualization suite
- Excel export functionality

## License

This system is designed for monitoring basic necessity prices in Iligan City.

---

**System**: Price Monitoring System - Iligan City  
**Version**: 1.0.0  
**Coverage**: Iligan City  
**Last Updated**: January 2026

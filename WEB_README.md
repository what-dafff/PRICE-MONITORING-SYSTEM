# Price Monitoring System - Web Application

## Installation & Setup

### Step 1: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

**If you encounter pip errors:**
- Make sure Python is in your PATH
- Try: `py -m pip install -r requirements.txt`
- Or: `python3 -m pip install -r requirements.txt`

### Step 2: Run the Web Application

```bash
python app.py
```

Or if that doesn't work:

```bash
python -m app
```

### Step 3: Access the Application

Open your browser and go to:

```
http://localhost:5000
```

## Web Interface Features

### 🏠 Home Page
- Dashboard with summary statistics
- Quick access buttons to all features
- Data period overview
- Submission reminders alert
- Sample data creation option

### 📊 Data Management
**Add Single Records**
- Date, Store, Product, Category
- Price, Unit, Municipality
- Real-time validation

**Bulk Import**
- Upload CSV files
- Automatic data validation
- Support for large datasets

### 📈 Analysis
**Comparative Price Analysis (OUTPUT 1)**
- Price changes per store per commodity
- Increase/Decrease indicators
- Percentage change calculations

**Prevailing Prices (OUTPUT 3)**
- Monthly prevailing price calculations
- Per product per municipality
- Automatic zero-value handling

**Top Products (OUTPUT 4)**
- Highest priced products
- Lowest priced products
- Products with highest price increase
- Products with highest price decrease

### 📉 Visualizations
**Graphical Charts (OUTPUT 2)**
- Monthly comparison charts
- Prevailing price pie charts
- Top products bar charts
- Price trend line charts
- All charts in professional format

### 📋 Reports
**Generate Reports**
- Comprehensive monthly reports
- All outputs included
- Text format display
- Copy to clipboard
- Download as TXT file

**Excel Export**
- Multi-sheet Excel files
- Separate sheets for each analysis
- Professional formatting
- Easy to share and distribute

### 🔔 Reminders
**Submission Tracking**
- Next deadline display
- Days until submission
- Reminder schedule
- Submission calendar

## CSV Format for Bulk Import

Required columns:
- `date` (YYYY-MM-DD)
- `store_name`
- `product_name`
- `category`
- `price` (numeric)
- `unit` (kg, liter, dozen, etc.)
- `municipality`

Example:
```csv
date,store_name,product_name,category,price,unit,municipality
2026-01-15,Gaisano Mall,NFA Rice,Rice,45.50,kg,Iligan City
2026-01-15,SM City Iligan,Commercial Rice,Rice,56.50,kg,Iligan City
```

## Getting Started

### First Time Users

1. Go to Home page
2. Click "Create Sample Data" button
3. System will create 3 months of sample data
4. Navigate to Analysis page to view data
5. Generate reports and charts

### Working with Your Own Data

#### Option 1: Add Individual Records
- Go to Data Management page
- Fill in the form and click "Add Record"
- Repeat for each record

#### Option 2: Import from CSV
- Prepare CSV file with proper format
- Go to Data Management page
- Click "Import CSV" section
- Select your file and click "Import Data"

## Features Breakdown

### Data Management
- ✅ Add single records
- ✅ Bulk CSV import
- ✅ Data validation
- ✅ Real-time feedback
- ✅ Data summary display

### Analysis
- ✅ Comparative analysis (Output 1)
- ✅ Prevailing price calculation (Output 3)
- ✅ Top products identification (Output 4)
- ✅ Multiple views and filters
- ✅ Export capabilities

### Visualizations
- ✅ Monthly comparison charts
- ✅ Prevailing price charts
- ✅ Top products charts
- ✅ Price trend charts
- ✅ Interactive charts
- ✅ High-quality images

### Reports
- ✅ Comprehensive reports
- ✅ Text format display
- ✅ Excel export
- ✅ Multiple sheet export
- ✅ Professional formatting

### Reminders
- ✅ Submission tracking
- ✅ Deadline alerts
- ✅ Reminder schedule
- ✅ Calendar view
- ✅ Status updates

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)  # Use different port
```

### Module Not Found Errors
Reinstall dependencies:
```bash
python -m pip install --upgrade -r requirements.txt
```

### Charts Not Displaying
- Ensure matplotlib backend is set to 'Agg'
- Clear browser cache
- Restart the application

### Data Not Saving
- Check folder permissions
- Ensure `price_data.csv` is not read-only
- Check disk space availability

## System Architecture

```
Price Monitoring System (Web)
├── app.py (Flask application)
├── config.py (Configuration)
├── data_manager.py (Data handling)
├── analysis.py (Analysis module)
├── visualization.py (Chart generation)
├── report_generator.py (Reports)
├── reminder.py (Reminders)
├── templates/ (HTML pages)
│   ├── base.html (Layout)
│   ├── index.html (Home)
│   ├── data_management.html
│   ├── analysis.html
│   ├── visualizations.html
│   ├── reports.html
│   ├── reminders.html
│   └── error pages
├── static/ (CSS & Assets)
│   ├── style.css
│   └── sample_import.csv
└── Other folders
    ├── price_data.csv (Data file)
    ├── reports/ (Generated reports)
    ├── visualizations/ (Generated charts)
    └── uploads/ (Uploaded files)
```

## Configuration

Edit `config.py` to customize:

- **Location**: City name and coverage
- **Submission Day**: Data submission deadline
- **Reminders**: Days before to send reminders
- **Products**: List of monitored products
- **Stores**: List of monitored stores
- **Analysis Method**: Mean, median, or mode for prevailing prices

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Any modern browser with JavaScript support

## System Requirements

- Python 3.8+
- 2GB RAM minimum
- 500MB disk space
- Modern web browser
- Internet connection (for Bootstrap CDN)

## Support & Maintenance

### Backing Up Data
Copy `price_data.csv` to a safe location regularly

### Exporting Data
Use Excel export feature or export CSV from the data management page

### Clearing Old Data
Delete `price_data.csv` to start fresh (data cannot be recovered)

## Performance Notes

- App works best with up to 10,000 records
- Charts may take 1-2 seconds to generate
- Large CSV imports (>5MB) may be slow
- Database is file-based (CSV), not recommended for real-time multi-user access

## Version

**Price Monitoring System v1.0.0 (Web)**
- Release Date: January 2026
- Coverage: Iligan City
- Language: Python/Flask
- Status: Production Ready

---

For more information, see the main README.md file.

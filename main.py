"""
Price Monitoring System - Main Application
Iligan City Coverage
"""

import sys
from datetime import datetime
from data_manager import DataManager
from analysis import PriceAnalyzer
from visualization import PriceVisualizer
from report_generator import ReportGenerator
from reminder import ReminderSystem
import config

def print_header():
    """Print system header"""
    print("\n" + "=" * 70)
    print(config.SYSTEM_NAME.center(70))
    print(f"Version {config.VERSION}".center(70))
    print("=" * 70 + "\n")

def print_menu():
    """Display main menu"""
    print("\n╔════════════════════════════════════════════════════════════════╗")
    print("║                         MAIN MENU                              ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    print("\n📊 DATA MANAGEMENT")
    print("  1. Load existing data")
    print("  2. Add new price record")
    print("  3. Import data from CSV")
    print("  4. View data summary")
    
    print("\n📈 ANALYSIS & REPORTS")
    print("  5. Generate monthly report (All Outputs)")
    print("  6. Comparative price analysis (Output 1)")
    print("  7. Generate prevailing prices (Output 3)")
    print("  8. Identify top 5 products (Output 4)")
    
    print("\n📉 VISUALIZATIONS")
    print("  9. Generate price trend chart (Output 2)")
    print("  10. Generate store comparison chart")
    print("  11. Generate all visualizations")
    
    print("\n⏰ REMINDERS")
    print("  12. Check data submission reminders")
    print("  13. View submission calendar")
    
    print("\n🔧 SYSTEM")
    print("  14. Create sample data")
    print("  15. Export to Excel")
    print("  0. Exit")
    
    print("\n" + "─" * 70)

def create_sample_data(dm):
    """Create sample data for testing"""
    import pandas as pd
    import numpy as np
    
    print("\n📝 Creating sample data...")
    
    # Sample products
    products = [
        ('Rice', 'NFA Rice', 'kg'),
        ('Rice', 'Commercial Rice', 'kg'),
        ('Fish', 'Tilapia', 'kg'),
        ('Fish', 'Bangus', 'kg'),
        ('Meat', 'Pork', 'kg'),
        ('Meat', 'Chicken', 'kg'),
        ('Vegetables', 'Tomato', 'kg'),
        ('Vegetables', 'Onion', 'kg'),
        ('Eggs', 'Chicken Eggs', 'dozen'),
        ('Cooking Oil', 'Vegetable Oil', 'liter')
    ]
    
    stores = ['Gaisano Mall', 'SM City Iligan', 'Public Market', 'CityMall', 'Palengke']
    
    # Generate data for last 3 months
    records = []
    base_date = datetime.now()
    
    for month_offset in range(3, 0, -1):
        year = base_date.year
        month = base_date.month - month_offset
        if month <= 0:
            month += 12
            year -= 1
        
        date = datetime(year, month, 15)  # Mid-month
        
        for store in stores:
            for category, product, unit in products:
                # Generate realistic prices with some variation
                base_prices = {
                    'NFA Rice': 40.0,
                    'Commercial Rice': 55.0,
                    'Tilapia': 120.0,
                    'Bangus': 180.0,
                    'Pork': 280.0,
                    'Chicken': 180.0,
                    'Tomato': 80.0,
                    'Onion': 90.0,
                    'Chicken Eggs': 85.0,
                    'Vegetable Oil': 150.0
                }
                
                base_price = base_prices.get(product, 100.0)
                # Add store variation and monthly trend
                store_factor = 0.9 + (stores.index(store) * 0.05)
                month_factor = 1.0 + (month_offset * 0.02)
                price = base_price * store_factor * month_factor + np.random.uniform(-5, 5)
                
                records.append({
                    'date': date,
                    'store_name': store,
                    'product_name': product,
                    'category': category,
                    'price': round(price, 2),
                    'unit': unit,
                    'municipality': config.CITY
                })
    
    # Create DataFrame and add to data manager
    records_df = pd.DataFrame(records)
    dm.add_bulk_records(records_df)
    dm.save_data()
    
    print(f"✅ Created {len(records)} sample records")
    print(f"   - Products: {len(products)}")
    print(f"   - Stores: {len(stores)}")
    print(f"   - Months: 3")

def run_analysis_menu(dm, analyzer, visualizer, report_gen):
    """Run analysis and reporting functions"""
    year = int(input("\nEnter year (e.g., 2026): "))
    month = int(input("Enter month (1-12): "))
    
    print(f"\n🔄 Processing data for {year}-{month:02d}...")
    
    # Generate monthly report
    print("\n" + "=" * 70)
    report = report_gen.generate_monthly_report(analyzer, year, month)
    print(report)
    
    # Ask if user wants visualizations
    viz_choice = input("\n📊 Generate visualizations? (y/n): ").lower()
    if viz_choice == 'y':
        generate_all_visualizations(analyzer, visualizer, year, month)

def generate_all_visualizations(analyzer, visualizer, year, month):
    """Generate all visualization charts"""
    print("\n📊 Generating visualizations...")
    
    # 1. Monthly comparison
    comparison = analyzer.comparative_analysis_store_commodity(year, month)
    if not comparison.empty:
        visualizer.plot_monthly_comparison(comparison, year, month)
        print("✅ Monthly comparison chart generated")
    
    # 2. Prevailing prices
    prevailing = analyzer.calculate_prevailing_price(year, month)
    if not prevailing.empty:
        visualizer.plot_prevailing_prices(prevailing, year, month)
        print("✅ Prevailing prices chart generated")
    
    # 3. Top products charts
    top_high = analyzer.identify_top_products(year, month, metric='highest', comparison_type='price')
    if not top_high.empty:
        visualizer.plot_top_products(top_high, metric='highest')
        print("✅ Top highest prices chart generated")
    
    top_low = analyzer.identify_top_products(year, month, metric='lowest', comparison_type='price')
    if not top_low.empty:
        visualizer.plot_top_products(top_low, metric='lowest')
        print("✅ Top lowest prices chart generated")
    
    # 4. Price trends for key products
    products = analyzer.dm.get_products()
    if products:
        for product in products[:3]:  # First 3 products
            trend = analyzer.get_price_trends(product, config.CITY, months=6)
            if not trend.empty:
                visualizer.plot_price_trend(trend, product, config.CITY)
        print(f"✅ Price trend charts generated for {min(3, len(products))} products")
    
    visualizer.close_all()
    print(f"\n✨ All visualizations saved to '{config.VISUALIZATIONS_FOLDER}/' folder")

def main():
    """Main application loop"""
    print_header()
    
    # Initialize components
    dm = DataManager()
    analyzer = PriceAnalyzer(dm)
    visualizer = PriceVisualizer()
    report_gen = ReportGenerator()
    reminder = ReminderSystem()
    
    # Check for reminders on startup
    reminders_today = reminder.check_reminders_today()
    if reminders_today:
        print("\n⚠️  REMINDERS TODAY ⚠️")
        for rem in reminders_today:
            print(rem['message'])
    
    # Main loop
    while True:
        print_menu()
        choice = input("\nEnter your choice: ").strip()
        
        try:
            if choice == '0':
                print("\n👋 Thank you for using the Price Monitoring System!")
                print("Goodbye!\n")
                sys.exit(0)
            
            elif choice == '1':
                dm.load_data()
                print(f"✅ Loaded {len(dm.data) if dm.data is not None else 0} records")
            
            elif choice == '2':
                print("\n📝 Add New Price Record")
                date = input("Date (YYYY-MM-DD): ")
                store = input("Store name: ")
                product = input("Product name: ")
                category = input("Category: ")
                price = float(input("Price: "))
                unit = input("Unit (e.g., kg, liter): ")
                municipality = input(f"Municipality (default: {config.CITY}): ") or config.CITY
                
                dm.add_record(date, store, product, category, price, unit, municipality)
                dm.save_data()
                print("✅ Record added successfully")
            
            elif choice == '3':
                filename = input("Enter CSV filename: ")
                import pandas as pd
                records = pd.read_csv(filename)
                dm.add_bulk_records(records)
                dm.save_data()
                print(f"✅ Imported {len(records)} records")
            
            elif choice == '4':
                if dm.data is not None and not dm.data.empty:
                    print(f"\n📊 Data Summary:")
                    print(f"   Total records: {len(dm.data)}")
                    print(f"   Products: {dm.data['product_name'].nunique()}")
                    print(f"   Stores: {dm.data['store_name'].nunique()}")
                    print(f"   Date range: {dm.data['date'].min()} to {dm.data['date'].max()}")
                    print(f"\n   Available months:")
                    for month_info in dm.get_available_months():
                        print(f"     - {month_info['year']}-{month_info['month']:02d}")
                else:
                    print("⚠️  No data loaded")
            
            elif choice == '5':
                run_analysis_menu(dm, analyzer, visualizer, report_gen)
            
            elif choice == '6':
                year = int(input("\nEnter year: "))
                month = int(input("Enter month: "))
                comparison = analyzer.comparative_analysis_store_commodity(year, month)
                if not comparison.empty:
                    print("\n" + "=" * 70)
                    print(comparison.to_string())
                else:
                    print("⚠️  No data available")
            
            elif choice == '7':
                year = int(input("\nEnter year: "))
                month = int(input("Enter month: "))
                prevailing = analyzer.calculate_prevailing_price(year, month)
                if not prevailing.empty:
                    print("\n" + "=" * 70)
                    print(prevailing.to_string())
                else:
                    print("⚠️  No data available")
            
            elif choice == '8':
                year = int(input("\nEnter year: "))
                month = int(input("Enter month: "))
                metric = input("Metric (highest/lowest): ").lower()
                comp_type = input("By price or change? ").lower()
                top = analyzer.identify_top_products(year, month, metric, comp_type)
                if not top.empty:
                    print("\n" + "=" * 70)
                    print(top.to_string())
                else:
                    print("⚠️  No data available")
            
            elif choice == '9':
                product = input("\nEnter product name: ")
                trend = analyzer.get_price_trends(product, config.CITY, months=6)
                if not trend.empty:
                    visualizer.plot_price_trend(trend, product, config.CITY)
                    print("✅ Chart generated")
                else:
                    print("⚠️  No data available")
            
            elif choice == '10':
                year = int(input("\nEnter year: "))
                month = int(input("Enter month: "))
                product = input("Enter product name: ")
                comparison = analyzer.get_store_comparison(year, month, product)
                if not comparison.empty:
                    visualizer.plot_store_comparison(comparison, product, year, month)
                    print("✅ Chart generated")
                else:
                    print("⚠️  No data available")
            
            elif choice == '11':
                year = int(input("\nEnter year: "))
                month = int(input("Enter month: "))
                generate_all_visualizations(analyzer, visualizer, year, month)
            
            elif choice == '12':
                print(reminder.generate_reminder_report())
            
            elif choice == '13':
                year = int(input("\nEnter year (default: current): ") or datetime.now().year)
                month = int(input("Enter month (default: current): ") or datetime.now().month)
                print(reminder.display_submission_calendar(year, month))
            
            elif choice == '14':
                confirm = input("\n⚠️  This will create sample data. Continue? (y/n): ")
                if confirm.lower() == 'y':
                    create_sample_data(dm)
                    dm.load_data()
            
            elif choice == '15':
                year = int(input("\nEnter year: "))
                month = int(input("Enter month: "))
                report_gen.export_to_excel(analyzer, year, month)
            
            else:
                print("❌ Invalid choice. Please try again.")
        
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please check your input and try again.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()

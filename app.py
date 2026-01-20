"""
Price Monitoring System - Web Application
Flask-based web interface for Iligan City price monitoring
"""

from flask import Flask, render_template, request, jsonify, send_file, flash, redirect, url_for
import os
import io
from datetime import datetime
import pandas as pd
from data_manager import DataManager
from analysis import PriceAnalyzer
from visualization import PriceVisualizer
from report_generator import ReportGenerator
from reminder import ReminderSystem
import config
import matplotlib
matplotlib.use('Agg')

app = Flask(__name__)
app.secret_key = 'price_monitoring_system_2026'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Initialize components
dm = DataManager()
analyzer = PriceAnalyzer(dm)
visualizer = PriceVisualizer()
report_gen = ReportGenerator()
reminder = ReminderSystem()

# Ensure folders exist
os.makedirs(config.REPORTS_FOLDER, exist_ok=True)
os.makedirs(config.VISUALIZATIONS_FOLDER, exist_ok=True)
os.makedirs('uploads', exist_ok=True)

@app.route('/')
def index():
    """Home page"""
    dm.load_data()
    
    summary = {}
    if dm.data is not None and not dm.data.empty:
        summary = {
            'total_records': len(dm.data),
            'products': dm.data['product_name'].nunique(),
            'stores': dm.data['store_name'].nunique(),
            'date_range': f"{dm.data['date'].min().strftime('%Y-%m-%d')} to {dm.data['date'].max().strftime('%Y-%m-%d')}"
        }
    
    available_months = dm.get_available_months()
    reminders_today = reminder.check_reminders_today()
    
    return render_template('index.html', 
                         summary=summary, 
                         available_months=available_months,
                         reminders_count=len(reminders_today),
                         system_name=config.SYSTEM_NAME,
                         city=config.CITY)

@app.route('/api/summary')
def get_summary():
    """API endpoint for data summary"""
    dm.load_data()
    
    if dm.data is None or dm.data.empty:
        return jsonify({'error': 'No data available'}), 404
    
    summary = analyzer.generate_summary_statistics(dm.data['year'].max(), dm.data['month'].max())
    return jsonify(summary)

@app.route('/data-management')
def data_management():
    """Data management page"""
    dm.load_data()
    
    products = dm.get_products()
    stores = dm.get_stores()
    categories = dm.get_categories()
    available_months = dm.get_available_months()
    
    return render_template('data_management.html',
                         products=products,
                         stores=stores,
                         categories=categories,
                         available_months=available_months,
                         total_records=len(dm.data) if dm.data is not None else 0)

@app.route('/api/add-record', methods=['POST'])
def add_record():
    """Add a new price record"""
    try:
        data = request.json
        dm.add_record(
            data['date'],
            data['store'],
            data['product'],
            data['category'],
            float(data['price']),
            data['unit'],
            data['municipality']
        )
        dm.save_data()
        return jsonify({'success': True, 'message': 'Record added successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/upload-csv', methods=['POST'])
def upload_csv():
    """Upload and import CSV file"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if not file.filename.endswith('.csv'):
            return jsonify({'success': False, 'error': 'File must be CSV format'}), 400
        
        # Read and save uploaded file
        df = pd.read_csv(file)
        
        # Validate required columns
        required_cols = ['date', 'store_name', 'product_name', 'category', 'price', 'unit', 'municipality']
        if not all(col in df.columns for col in required_cols):
            return jsonify({'success': False, 'error': 'Missing required columns'}), 400
        
        dm.add_bulk_records(df)
        dm.save_data()
        
        return jsonify({'success': True, 'message': f'Imported {len(df)} records successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/analysis')
def analysis():
    """Analysis page"""
    dm.load_data()
    available_months = dm.get_available_months()
    
    return render_template('analysis.html',
                         available_months=available_months,
                         products=dm.get_products())

@app.route('/api/comparative-analysis', methods=['POST'])
def comparative_analysis():
    """Get comparative price analysis"""
    try:
        data = request.json
        year = int(data['year'])
        month = int(data['month'])
        
        dm.load_data()
        comparison = analyzer.comparative_analysis_store_commodity(year, month)
        
        if comparison.empty:
            return jsonify({'error': 'No data available'}), 404
        
        # Format for JSON
        result = comparison[[
            'store_name', 'product_name', 'current_price', 'previous_price',
            'price_change', 'percent_change', 'status'
        ]].to_dict('records')
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/prevailing-prices', methods=['POST'])
def prevailing_prices():
    """Get prevailing prices"""
    try:
        data = request.json
        year = int(data['year'])
        month = int(data['month'])
        
        dm.load_data()
        prevailing = analyzer.calculate_prevailing_price(year, month)
        
        if prevailing.empty:
            return jsonify({'error': 'No data available'}), 404
        
        result = prevailing[[
            'product_name', 'municipality', 'prevailing_price'
        ]].to_dict('records')
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/top-products', methods=['POST'])
def top_products():
    """Get top products"""
    try:
        data = request.json
        year = int(data['year'])
        month = int(data['month'])
        metric = data.get('metric', 'highest')
        
        dm.load_data()
        top = analyzer.identify_top_products(year, month, metric=metric, comparison_type='price')
        
        if top.empty:
            return jsonify({'error': 'No data available'}), 404
        
        result = top[[
            'rank', 'product_name', 'average_price'
        ]].to_dict('records')
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/visualizations')
def visualizations():
    """Visualizations page"""
    dm.load_data()
    available_months = dm.get_available_months()
    products = dm.get_products()
    
    return render_template('visualizations.html',
                         available_months=available_months,
                         products=products,
                         city=config.CITY)

@app.route('/api/generate-chart', methods=['POST'])
def generate_chart():
    """Generate a chart"""
    try:
        data = request.json
        chart_type = data['type']
        year = int(data['year'])
        month = int(data['month'])
        product = data.get('product', None)
        
        dm.load_data()
        
        if chart_type == 'monthly_comparison':
            comparison = analyzer.comparative_analysis_store_commodity(year, month)
            if comparison.empty:
                return jsonify({'error': 'No data available'}), 404
            
            fig = visualizer.plot_monthly_comparison(comparison, year, month, save=False)
        
        elif chart_type == 'prevailing':
            prevailing = analyzer.calculate_prevailing_price(year, month)
            if prevailing.empty:
                return jsonify({'error': 'No data available'}), 404
            
            fig = visualizer.plot_prevailing_prices(prevailing, year, month, save=False)
        
        elif chart_type == 'top_highest':
            top = analyzer.identify_top_products(year, month, metric='highest')
            if top.empty:
                return jsonify({'error': 'No data available'}), 404
            
            fig = visualizer.plot_top_products(top, metric='highest', save=False)
        
        elif chart_type == 'top_lowest':
            top = analyzer.identify_top_products(year, month, metric='lowest')
            if top.empty:
                return jsonify({'error': 'No data available'}), 404
            
            fig = visualizer.plot_top_products(top, metric='lowest', save=False)
        
        elif chart_type == 'trend' and product:
            trend = analyzer.get_price_trends(product, config.CITY, months=6)
            if trend.empty:
                return jsonify({'error': 'No data available'}), 404
            
            fig = visualizer.plot_price_trend(trend, product, config.CITY, save=False)
        
        else:
            return jsonify({'error': 'Invalid chart type'}), 400
        
        # Save to bytes
        img_io = io.BytesIO()
        fig.savefig(img_io, format='png', dpi=100, bbox_inches='tight')
        img_io.seek(0)
        visualizer.close_all()
        
        # Encode to base64
        import base64
        img_base64 = base64.b64encode(img_io.getvalue()).decode()
        
        return jsonify({'success': True, 'image': f'data:image/png;base64,{img_base64}'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/reports')
def reports():
    """Reports page"""
    dm.load_data()
    available_months = dm.get_available_months()
    
    return render_template('reports.html',
                         available_months=available_months)

@app.route('/api/generate-report', methods=['POST'])
def generate_report():
    """Generate comprehensive report"""
    try:
        data = request.json
        year = int(data['year'])
        month = int(data['month'])
        
        dm.load_data()
        report_text = report_gen.generate_monthly_report(analyzer, year, month, save=True)
        
        return jsonify({
            'success': True,
            'report': report_text,
            'message': 'Report generated and saved'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/export-excel', methods=['POST'])
def export_excel():
    """Export to Excel"""
    try:
        data = request.json
        year = int(data['year'])
        month = int(data['month'])
        
        dm.load_data()
        filepath = report_gen.export_to_excel(analyzer, year, month)
        
        return send_file(filepath, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/reminders')
def reminders():
    """Reminders page"""
    reminder_report = reminder.generate_reminder_report()
    submission_status = reminder.get_submission_status()
    
    return render_template('reminders.html',
                         reminder_report=reminder_report,
                         status=submission_status)

@app.route('/api/submission-status')
def submission_status():
    """Get submission status"""
    status = reminder.get_submission_status()
    
    return jsonify({
        'submission_date': status['submission_date'].strftime('%Y-%m-%d'),
        'days_until': status['days_until_submission'],
        'is_overdue': status['is_overdue'],
        'reminders': [
            {
                'date': r['date'].strftime('%Y-%m-%d'),
                'days_before': r['days_before']
            } for r in status['next_reminders']
        ]
    })

@app.route('/create-sample-data', methods=['POST'])
def create_sample_data():
    """Create sample data"""
    try:
        import numpy as np
        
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
        
        records = []
        base_date = datetime.now()
        
        for month_offset in range(3, 0, -1):
            year = base_date.year
            month = base_date.month - month_offset
            if month <= 0:
                month += 12
                year -= 1
            
            date = datetime(year, month, 15)
            
            for store in stores:
                for category, product, unit in products:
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
        
        records_df = pd.DataFrame(records)
        dm.add_bulk_records(records_df)
        dm.save_data()
        
        return jsonify({
            'success': True,
            'message': f'Created {len(records)} sample records'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.errorhandler(404)
def not_found(e):
    """404 error handler"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(e):
    """500 error handler"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    print(f"\n{'='*70}")
    print(f"{config.SYSTEM_NAME}".center(70))
    print(f"{'='*70}")
    print(f"\n🚀 Starting web application...")
    print(f"📍 Access the application at: http://localhost:5000")
    print(f"🏙️  Coverage: {config.CITY}")
    print(f"\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='localhost', port=5000)

"""
Data Manager Module
Handles data loading, saving, and validation
"""

import pandas as pd
import os
from datetime import datetime
import config

class DataManager:
    def __init__(self, data_file=None):
        self.data_file = data_file or config.DATA_FILE
        self.data = None
        
    def initialize_data_file(self):
        """Create initial data structure if file doesn't exist"""
        if not os.path.exists(self.data_file):
            # Create sample structure
            df = pd.DataFrame(columns=[
                'date', 'year', 'month', 'store_name', 'product_name', 
                'category', 'price', 'unit', 'municipality'
            ])
            df.to_csv(self.data_file, index=False)
            print(f"Initialized data file: {self.data_file}")
    
    def load_data(self):
        """Load price data from CSV file"""
        try:
            if os.path.exists(self.data_file):
                self.data = pd.read_csv(self.data_file)
                self.data['date'] = pd.to_datetime(self.data['date'])
                print(f"Loaded {len(self.data)} records from {self.data_file}")
                return self.data
            else:
                print(f"Data file not found: {self.data_file}")
                self.initialize_data_file()
                return pd.DataFrame()
        except Exception as e:
            print(f"Error loading data: {e}")
            return pd.DataFrame()
    
    def add_record(self, date, store_name, product_name, category, price, unit, municipality):
        """Add a single price record"""
        date_obj = pd.to_datetime(date)
        new_record = pd.DataFrame([{
            'date': date_obj,
            'year': date_obj.year,
            'month': date_obj.month,
            'store_name': store_name,
            'product_name': product_name,
            'category': category,
            'price': float(price),
            'unit': unit,
            'municipality': municipality
        }])
        
        if self.data is None:
            self.data = new_record
        else:
            self.data = pd.concat([self.data, new_record], ignore_index=True)
        
        return True
    
    def add_bulk_records(self, records_df):
        """Add multiple records from a DataFrame"""
        records_df['date'] = pd.to_datetime(records_df['date'])
        records_df['year'] = records_df['date'].dt.year
        records_df['month'] = records_df['date'].dt.month
        
        if self.data is None:
            self.data = records_df
        else:
            self.data = pd.concat([self.data, records_df], ignore_index=True)
        
        return True
    
    def save_data(self):
        """Save current data to CSV file"""
        try:
            if self.data is not None:
                self.data.to_csv(self.data_file, index=False)
                print(f"Data saved successfully to {self.data_file}")
                return True
            else:
                print("No data to save")
                return False
        except Exception as e:
            print(f"Error saving data: {e}")
            return False
    
    def get_data_by_date_range(self, start_date, end_date):
        """Filter data by date range"""
        if self.data is None or len(self.data) == 0:
            return pd.DataFrame()
        
        mask = (self.data['date'] >= start_date) & (self.data['date'] <= end_date)
        return self.data[mask]
    
    def get_data_by_month(self, year, month):
        """Get data for a specific month"""
        if self.data is None or len(self.data) == 0:
            return pd.DataFrame()
        
        mask = (self.data['year'] == year) & (self.data['month'] == month)
        return self.data[mask]
    
    def get_stores(self):
        """Get list of unique stores"""
        if self.data is None or len(self.data) == 0:
            return []
        return sorted(self.data['store_name'].unique().tolist())
    
    def get_products(self):
        """Get list of unique products"""
        if self.data is None or len(self.data) == 0:
            return []
        return sorted(self.data['product_name'].unique().tolist())
    
    def get_categories(self):
        """Get list of unique categories"""
        if self.data is None or len(self.data) == 0:
            return []
        return sorted(self.data['category'].unique().tolist())
    
    def get_available_months(self):
        """Get list of available year-month combinations"""
        if self.data is None or len(self.data) == 0:
            return []
        
        months = self.data.groupby(['year', 'month']).size().reset_index()[['year', 'month']]
        return months.to_dict('records')

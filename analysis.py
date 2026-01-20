"""
Analysis Module
Performs price analysis including comparisons, trends, and prevailing prices
"""

import pandas as pd
import numpy as np
from datetime import datetime
import config

class PriceAnalyzer:
    def __init__(self, data_manager):
        self.dm = data_manager
    
    def comparative_analysis_store_commodity(self, year, month, previous_year=None, previous_month=None):
        """
        OUTPUT 1: Comparative Price Analysis per store per commodity
        Shows increase/decrease from previous month
        """
        # Get current month data
        current_data = self.dm.get_data_by_month(year, month)
        
        if current_data.empty:
            return pd.DataFrame()
        
        # Calculate previous month
        if previous_year is None or previous_month is None:
            if month == 1:
                previous_month = 12
                previous_year = year - 1
            else:
                previous_month = month - 1
                previous_year = year
        
        # Get previous month data
        previous_data = self.dm.get_data_by_month(previous_year, previous_month)
        
        # Calculate average price per store per product for current month
        current_avg = current_data.groupby(['store_name', 'product_name'])['price'].mean().reset_index()
        current_avg.columns = ['store_name', 'product_name', 'current_price']
        
        # Calculate average price per store per product for previous month
        if not previous_data.empty:
            previous_avg = previous_data.groupby(['store_name', 'product_name'])['price'].mean().reset_index()
            previous_avg.columns = ['store_name', 'product_name', 'previous_price']
            
            # Merge current and previous
            comparison = pd.merge(current_avg, previous_avg, 
                                on=['store_name', 'product_name'], 
                                how='left')
            
            # Calculate change
            comparison['price_change'] = comparison['current_price'] - comparison['previous_price'].fillna(0)
            comparison['percent_change'] = ((comparison['price_change'] / 
                                           comparison['previous_price'].replace(0, np.nan)) * 100).round(2)
            
            # Add status
            comparison['status'] = comparison['price_change'].apply(
                lambda x: 'Increase' if x > 0 else ('Decrease' if x < 0 else 'No Change')
            )
        else:
            comparison = current_avg.copy()
            comparison['previous_price'] = 0
            comparison['price_change'] = 0
            comparison['percent_change'] = 0
            comparison['status'] = 'New Entry'
        
        comparison['analysis_date'] = f"{year}-{month:02d}"
        comparison['compared_to'] = f"{previous_year}-{previous_month:02d}"
        
        return comparison
    
    def calculate_prevailing_price(self, year, month):
        """
        OUTPUT 3: Generate prevailing price for the month
        If values are 0, no changes
        """
        data = self.dm.get_data_by_month(year, month)
        
        if data.empty:
            return pd.DataFrame()
        
        # Filter out zero prices
        data_non_zero = data[data['price'] > 0]
        
        if config.PREVAILING_PRICE_METHOD == "median":
            prevailing = data_non_zero.groupby(['product_name', 'municipality'])['price'].median()
        elif config.PREVAILING_PRICE_METHOD == "mean":
            prevailing = data_non_zero.groupby(['product_name', 'municipality'])['price'].mean()
        else:  # mode
            prevailing = data_non_zero.groupby(['product_name', 'municipality'])['price'].apply(
                lambda x: x.mode()[0] if len(x.mode()) > 0 else x.median()
            )
        
        prevailing_df = prevailing.reset_index()
        prevailing_df.columns = ['product_name', 'municipality', 'prevailing_price']
        prevailing_df['year'] = year
        prevailing_df['month'] = month
        prevailing_df['prevailing_price'] = prevailing_df['prevailing_price'].round(2)
        
        return prevailing_df
    
    def identify_top_products(self, year, month, metric='highest', comparison_type='price'):
        """
        OUTPUT 4: Identify top 5 products with highest or lowest prices
        metric: 'highest' or 'lowest'
        comparison_type: 'price' or 'change'
        """
        if comparison_type == 'price':
            # Top 5 by absolute price
            data = self.dm.get_data_by_month(year, month)
            if data.empty:
                return pd.DataFrame()
            
            avg_prices = data.groupby('product_name')['price'].mean().reset_index()
            avg_prices.columns = ['product_name', 'average_price']
            
            if metric == 'highest':
                top_products = avg_prices.nlargest(config.TOP_PRODUCTS_COUNT, 'average_price')
            else:
                top_products = avg_prices.nsmallest(config.TOP_PRODUCTS_COUNT, 'average_price')
            
            top_products['rank'] = range(1, len(top_products) + 1)
            top_products['metric'] = f"{metric.capitalize()} Price"
            
        else:  # comparison by change
            # Top 5 by price change
            comparison = self.comparative_analysis_store_commodity(year, month)
            if comparison.empty:
                return pd.DataFrame()
            
            avg_change = comparison.groupby('product_name')['price_change'].mean().reset_index()
            avg_change.columns = ['product_name', 'average_change']
            
            if metric == 'highest':
                top_products = avg_change.nlargest(config.TOP_PRODUCTS_COUNT, 'average_change')
            else:
                top_products = avg_change.nsmallest(config.TOP_PRODUCTS_COUNT, 'average_change')
            
            top_products['rank'] = range(1, len(top_products) + 1)
            top_products['metric'] = f"{metric.capitalize()} Change"
        
        top_products['year'] = year
        top_products['month'] = month
        
        return top_products
    
    def get_price_trends(self, product_name, municipality=None, months=6):
        """
        Get price trend data for visualization
        Used for OUTPUT 2: Graphical Visualization
        """
        if self.dm.data is None or self.dm.data.empty:
            return pd.DataFrame()
        
        data = self.dm.data.copy()
        
        # Filter by product
        data = data[data['product_name'] == product_name]
        
        # Filter by municipality if specified
        if municipality:
            data = data[data['municipality'] == municipality]
        
        if data.empty:
            return pd.DataFrame()
        
        # Sort by date
        data = data.sort_values('date')
        
        # Group by year-month and calculate average
        data['year_month'] = data['date'].dt.to_period('M')
        trend = data.groupby('year_month')['price'].mean().reset_index()
        trend.columns = ['period', 'average_price']
        
        # Get last N months
        if len(trend) > months:
            trend = trend.tail(months)
        
        return trend
    
    def get_store_comparison(self, year, month, product_name):
        """
        Compare prices across stores for a specific product
        """
        data = self.dm.get_data_by_month(year, month)
        
        if data.empty:
            return pd.DataFrame()
        
        data = data[data['product_name'] == product_name]
        
        if data.empty:
            return pd.DataFrame()
        
        store_comparison = data.groupby('store_name')['price'].agg(['mean', 'min', 'max', 'count']).reset_index()
        store_comparison.columns = ['store_name', 'average_price', 'min_price', 'max_price', 'sample_count']
        store_comparison = store_comparison.round(2)
        
        return store_comparison
    
    def generate_summary_statistics(self, year, month):
        """
        Generate overall summary statistics for the month
        """
        data = self.dm.get_data_by_month(year, month)
        
        if data.empty:
            return {}
        
        summary = {
            'year': year,
            'month': month,
            'total_records': len(data),
            'unique_products': data['product_name'].nunique(),
            'unique_stores': data['store_name'].nunique(),
            'avg_price_all': round(data['price'].mean(), 2),
            'min_price': round(data['price'].min(), 2),
            'max_price': round(data['price'].max(), 2),
            'date_range': f"{data['date'].min().strftime('%Y-%m-%d')} to {data['date'].max().strftime('%Y-%m-%d')}"
        }
        
        return summary

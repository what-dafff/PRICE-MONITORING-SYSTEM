"""
Visualization Module
Creates graphical visualizations of price trends and comparisons
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime
import config

class PriceVisualizer:
    def __init__(self, output_folder=None):
        self.output_folder = output_folder or config.VISUALIZATIONS_FOLDER
        
        # Create output folder if it doesn't exist
        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)
        
        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = config.FIGURE_SIZE
    
    def plot_price_trend(self, trend_data, product_name, municipality=None, save=True):
        """
        OUTPUT 2: Graphical Visualization of Price trend per product per municipality/city
        """
        if trend_data.empty:
            print(f"No data available for {product_name}")
            return None
        
        fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
        
        # Convert period to string for plotting
        x_labels = trend_data['period'].astype(str).tolist()
        y_values = trend_data['average_price'].tolist()
        
        # Create line plot
        ax.plot(x_labels, y_values, marker='o', linewidth=2, markersize=8, 
                color='#2E86AB', label='Average Price')
        
        # Fill area under curve
        ax.fill_between(range(len(x_labels)), y_values, alpha=0.3, color='#2E86AB')
        
        # Customize plot
        title = f"Price Trend: {product_name}"
        if municipality:
            title += f" - {municipality}"
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel("Period (Year-Month)", fontsize=12, fontweight='bold')
        ax.set_ylabel("Price (PHP)", fontsize=12, fontweight='bold')
        
        # Rotate x-axis labels
        plt.xticks(rotation=45, ha='right')
        
        # Add value labels on points
        for i, (x, y) in enumerate(zip(x_labels, y_values)):
            ax.annotate(f'₱{y:.2f}', 
                       xy=(i, y), 
                       xytext=(0, 10),
                       textcoords='offset points',
                       ha='center',
                       fontsize=9,
                       bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
        
        # Add grid
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        plt.tight_layout()
        
        if save:
            municipality_str = f"_{municipality}" if municipality else ""
            filename = f"trend_{product_name.replace(' ', '_')}{municipality_str}_{datetime.now().strftime('%Y%m%d')}.png"
            filepath = os.path.join(self.output_folder, filename)
            plt.savefig(filepath, dpi=config.DPI, bbox_inches='tight')
            print(f"Saved: {filepath}")
        
        return fig
    
    def plot_store_comparison(self, comparison_data, product_name, year, month, save=True):
        """
        Compare prices across stores for a specific product
        """
        if comparison_data.empty:
            print(f"No data available for {product_name}")
            return None
        
        fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
        
        stores = comparison_data['store_name'].tolist()
        avg_prices = comparison_data['average_price'].tolist()
        
        # Create bar chart
        bars = ax.bar(stores, avg_prices, color=sns.color_palette(config.COLOR_PALETTE, len(stores)))
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'₱{height:.2f}',
                       xy=(bar.get_x() + bar.get_width() / 2, height),
                       xytext=(0, 3),
                       textcoords="offset points",
                       ha='center', va='bottom',
                       fontsize=10,
                       fontweight='bold')
        
        # Customize plot
        ax.set_title(f"Store Price Comparison: {product_name} ({year}-{month:02d})", 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel("Store", fontsize=12, fontweight='bold')
        ax.set_ylabel("Average Price (PHP)", fontsize=12, fontweight='bold')
        
        # Rotate x-axis labels if needed
        plt.xticks(rotation=45, ha='right')
        
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save:
            filename = f"store_comparison_{product_name.replace(' ', '_')}_{year}{month:02d}_{datetime.now().strftime('%Y%m%d')}.png"
            filepath = os.path.join(self.output_folder, filename)
            plt.savefig(filepath, dpi=config.DPI, bbox_inches='tight')
            print(f"Saved: {filepath}")
        
        return fig
    
    def plot_top_products(self, top_products_data, metric='highest', save=True):
        """
        Visualize top 5 products (highest or lowest)
        """
        if top_products_data.empty:
            print("No data available")
            return None
        
        fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
        
        products = top_products_data['product_name'].tolist()
        
        # Determine which column to plot
        if 'average_price' in top_products_data.columns:
            values = top_products_data['average_price'].tolist()
            ylabel = "Average Price (PHP)"
            value_prefix = "₱"
        else:
            values = top_products_data['average_change'].tolist()
            ylabel = "Price Change (PHP)"
            value_prefix = "₱"
        
        # Create horizontal bar chart
        colors = ['#D62828' if v < 0 else '#2E86AB' for v in values]
        bars = ax.barh(products, values, color=colors)
        
        # Add value labels
        for i, (bar, val) in enumerate(zip(bars, values)):
            width = bar.get_width()
            ax.annotate(f'{value_prefix}{val:.2f}',
                       xy=(width, bar.get_y() + bar.get_height() / 2),
                       xytext=(5 if width >= 0 else -5, 0),
                       textcoords="offset points",
                       ha='left' if width >= 0 else 'right',
                       va='center',
                       fontsize=10,
                       fontweight='bold')
        
        # Customize plot
        year = top_products_data['year'].iloc[0] if 'year' in top_products_data.columns else ''
        month = top_products_data['month'].iloc[0] if 'month' in top_products_data.columns else ''
        metric_type = top_products_data['metric'].iloc[0] if 'metric' in top_products_data.columns else metric
        
        ax.set_title(f"Top {len(products)} Products - {metric_type} ({year}-{month:02d})", 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel(ylabel, fontsize=12, fontweight='bold')
        ax.set_ylabel("Product", fontsize=12, fontweight='bold')
        
        ax.grid(True, alpha=0.3, axis='x')
        
        plt.tight_layout()
        
        if save:
            filename = f"top_products_{metric}_{year}{month:02d}_{datetime.now().strftime('%Y%m%d')}.png"
            filepath = os.path.join(self.output_folder, filename)
            plt.savefig(filepath, dpi=config.DPI, bbox_inches='tight')
            print(f"Saved: {filepath}")
        
        return fig
    
    def plot_monthly_comparison(self, comparison_data, year, month, save=True):
        """
        Visualize price changes across all products
        """
        if comparison_data.empty:
            print("No data available")
            return None
        
        # Aggregate by product (average across stores)
        product_summary = comparison_data.groupby('product_name').agg({
            'current_price': 'mean',
            'previous_price': 'mean',
            'price_change': 'mean'
        }).reset_index()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # Plot 1: Current vs Previous Prices
        products = product_summary['product_name'].tolist()
        x = range(len(products))
        width = 0.35
        
        ax1.bar([i - width/2 for i in x], product_summary['previous_price'], 
                width, label='Previous Month', color='#A8DADC')
        ax1.bar([i + width/2 for i in x], product_summary['current_price'], 
                width, label='Current Month', color='#2E86AB')
        
        ax1.set_xlabel('Product', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Price (PHP)', fontsize=12, fontweight='bold')
        ax1.set_title(f'Price Comparison: Current vs Previous Month ({year}-{month:02d})', 
                     fontsize=14, fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels(products, rotation=45, ha='right')
        ax1.legend()
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Plot 2: Price Changes
        colors = ['#D62828' if v < 0 else '#2E86AB' if v > 0 else '#CCCCCC' 
                 for v in product_summary['price_change']]
        ax2.bar(products, product_summary['price_change'], color=colors)
        
        ax2.set_xlabel('Product', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Price Change (PHP)', fontsize=12, fontweight='bold')
        ax2.set_title(f'Price Change from Previous Month ({year}-{month:02d})', 
                     fontsize=14, fontweight='bold')
        ax2.set_xticklabels(products, rotation=45, ha='right')
        ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        ax2.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save:
            filename = f"monthly_comparison_{year}{month:02d}_{datetime.now().strftime('%Y%m%d')}.png"
            filepath = os.path.join(self.output_folder, filename)
            plt.savefig(filepath, dpi=config.DPI, bbox_inches='tight')
            print(f"Saved: {filepath}")
        
        return fig
    
    def plot_prevailing_prices(self, prevailing_data, year, month, save=True):
        """
        Visualize prevailing prices by product
        """
        if prevailing_data.empty:
            print("No data available")
            return None
        
        fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
        
        products = prevailing_data['product_name'].tolist()
        prices = prevailing_data['prevailing_price'].tolist()
        
        # Create bar chart
        bars = ax.bar(products, prices, color=sns.color_palette(config.COLOR_PALETTE, len(products)))
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'₱{height:.2f}',
                       xy=(bar.get_x() + bar.get_width() / 2, height),
                       xytext=(0, 3),
                       textcoords="offset points",
                       ha='center', va='bottom',
                       fontsize=9,
                       fontweight='bold')
        
        ax.set_title(f"Prevailing Prices by Product ({year}-{month:02d})", 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel("Product", fontsize=12, fontweight='bold')
        ax.set_ylabel("Prevailing Price (PHP)", fontsize=12, fontweight='bold')
        
        plt.xticks(rotation=45, ha='right')
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save:
            filename = f"prevailing_prices_{year}{month:02d}_{datetime.now().strftime('%Y%m%d')}.png"
            filepath = os.path.join(self.output_folder, filename)
            plt.savefig(filepath, dpi=config.DPI, bbox_inches='tight')
            print(f"Saved: {filepath}")
        
        return fig
    
    def close_all(self):
        """Close all open figures"""
        plt.close('all')

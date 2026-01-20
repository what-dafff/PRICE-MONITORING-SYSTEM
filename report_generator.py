"""
Report Generator Module
Generates comprehensive reports with all outputs
"""

import pandas as pd
import os
from datetime import datetime
from tabulate import tabulate
import config

class ReportGenerator:
    def __init__(self, output_folder=None):
        self.output_folder = output_folder or config.REPORTS_FOLDER
        
        # Create output folder if it doesn't exist
        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)
    
    def generate_monthly_report(self, analyzer, year, month, save=True):
        """
        Generate comprehensive monthly report with all 4 outputs
        """
        report_lines = []
        
        # Header
        report_lines.append("=" * 80)
        report_lines.append(config.SYSTEM_NAME.center(80))
        report_lines.append("MONTHLY PRICE MONITORING REPORT".center(80))
        report_lines.append("=" * 80)
        report_lines.append(f"\nReport Period: {year}-{month:02d}")
        report_lines.append(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append(f"Coverage: {config.CITY}")
        report_lines.append("\n" + "=" * 80)
        
        # Summary Statistics
        summary = analyzer.generate_summary_statistics(year, month)
        if summary:
            report_lines.append("\n### SUMMARY STATISTICS ###\n")
            report_lines.append(f"Total Records: {summary['total_records']}")
            report_lines.append(f"Unique Products: {summary['unique_products']}")
            report_lines.append(f"Unique Stores: {summary['unique_stores']}")
            report_lines.append(f"Average Price (All Products): ₱{summary['avg_price_all']}")
            report_lines.append(f"Price Range: ₱{summary['min_price']} - ₱{summary['max_price']}")
            report_lines.append(f"Data Collection Period: {summary['date_range']}")
        
        # OUTPUT 1: Comparative Price Analysis
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\n### OUTPUT 1: COMPARATIVE PRICE ANALYSIS ###")
        report_lines.append("(Price Changes per Store per Commodity)\n")
        
        comparison = analyzer.comparative_analysis_store_commodity(year, month)
        if not comparison.empty:
            # Format for display
            display_df = comparison[['store_name', 'product_name', 'previous_price', 
                                    'current_price', 'price_change', 'percent_change', 'status']]
            display_df.columns = ['Store', 'Product', 'Previous Price', 'Current Price', 
                                 'Change (₱)', 'Change (%)', 'Status']
            
            report_lines.append(tabulate(display_df, headers='keys', tablefmt='grid', 
                                        showindex=False, floatfmt='.2f'))
        else:
            report_lines.append("No data available for comparison.")
        
        # OUTPUT 3: Prevailing Prices
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\n### OUTPUT 3: PREVAILING PRICES FOR THE MONTH ###")
        report_lines.append(f"(Calculation Method: {config.PREVAILING_PRICE_METHOD.upper()})\n")
        
        prevailing = analyzer.calculate_prevailing_price(year, month)
        if not prevailing.empty:
            display_df = prevailing[['product_name', 'municipality', 'prevailing_price']]
            display_df.columns = ['Product', 'Municipality', 'Prevailing Price (₱)']
            
            report_lines.append(tabulate(display_df, headers='keys', tablefmt='grid', 
                                        showindex=False, floatfmt='.2f'))
        else:
            report_lines.append("No data available for prevailing prices.")
        
        # OUTPUT 4a: Top 5 Highest Priced Products
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\n### OUTPUT 4a: TOP 5 HIGHEST PRICED PRODUCTS ###\n")
        
        top_high = analyzer.identify_top_products(year, month, metric='highest', comparison_type='price')
        if not top_high.empty:
            display_df = top_high[['rank', 'product_name', 'average_price']]
            display_df.columns = ['Rank', 'Product', 'Average Price (₱)']
            
            report_lines.append(tabulate(display_df, headers='keys', tablefmt='grid', 
                                        showindex=False, floatfmt='.2f'))
        else:
            report_lines.append("No data available.")
        
        # OUTPUT 4b: Top 5 Lowest Priced Products
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\n### OUTPUT 4b: TOP 5 LOWEST PRICED PRODUCTS ###\n")
        
        top_low = analyzer.identify_top_products(year, month, metric='lowest', comparison_type='price')
        if not top_low.empty:
            display_df = top_low[['rank', 'product_name', 'average_price']]
            display_df.columns = ['Rank', 'Product', 'Average Price (₱)']
            
            report_lines.append(tabulate(display_df, headers='keys', tablefmt='grid', 
                                        showindex=False, floatfmt='.2f'))
        else:
            report_lines.append("No data available.")
        
        # OUTPUT 4c: Top 5 Products with Highest Price Increase
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\n### OUTPUT 4c: TOP 5 PRODUCTS WITH HIGHEST PRICE INCREASE ###\n")
        
        top_increase = analyzer.identify_top_products(year, month, metric='highest', comparison_type='change')
        if not top_increase.empty:
            display_df = top_increase[['rank', 'product_name', 'average_change']]
            display_df.columns = ['Rank', 'Product', 'Average Increase (₱)']
            
            report_lines.append(tabulate(display_df, headers='keys', tablefmt='grid', 
                                        showindex=False, floatfmt='.2f'))
        else:
            report_lines.append("No data available.")
        
        # OUTPUT 4d: Top 5 Products with Highest Price Decrease
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\n### OUTPUT 4d: TOP 5 PRODUCTS WITH HIGHEST PRICE DECREASE ###\n")
        
        top_decrease = analyzer.identify_top_products(year, month, metric='lowest', comparison_type='change')
        if not top_decrease.empty:
            display_df = top_decrease[['rank', 'product_name', 'average_change']]
            display_df.columns = ['Rank', 'Product', 'Average Decrease (₱)']
            
            report_lines.append(tabulate(display_df, headers='keys', tablefmt='grid', 
                                        showindex=False, floatfmt='.2f'))
        else:
            report_lines.append("No data available.")
        
        # Footer
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\nNOTE: Visualizations (OUTPUT 2) are generated separately as PNG files.")
        report_lines.append(f"Check the '{config.VISUALIZATIONS_FOLDER}' folder for graphical charts.")
        report_lines.append("\n" + "=" * 80)
        report_lines.append("\nEnd of Report\n")
        
        # Combine all lines
        report_text = "\n".join(report_lines)
        
        # Save to file
        if save:
            filename = f"monthly_report_{year}_{month:02d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            filepath = os.path.join(self.output_folder, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(report_text)
            
            print(f"\nReport saved: {filepath}")
        
        return report_text
    
    def export_to_excel(self, analyzer, year, month):
        """
        Export all analysis results to Excel file with multiple sheets
        """
        filename = f"price_analysis_{year}_{month:02d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        filepath = os.path.join(self.output_folder, filename)
        
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            # Sheet 1: Summary
            summary = analyzer.generate_summary_statistics(year, month)
            if summary:
                summary_df = pd.DataFrame([summary])
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            # Sheet 2: Comparative Analysis
            comparison = analyzer.comparative_analysis_store_commodity(year, month)
            if not comparison.empty:
                comparison.to_excel(writer, sheet_name='Comparative Analysis', index=False)
            
            # Sheet 3: Prevailing Prices
            prevailing = analyzer.calculate_prevailing_price(year, month)
            if not prevailing.empty:
                prevailing.to_excel(writer, sheet_name='Prevailing Prices', index=False)
            
            # Sheet 4: Top Products - Highest Prices
            top_high = analyzer.identify_top_products(year, month, metric='highest', comparison_type='price')
            if not top_high.empty:
                top_high.to_excel(writer, sheet_name='Top Highest Prices', index=False)
            
            # Sheet 5: Top Products - Lowest Prices
            top_low = analyzer.identify_top_products(year, month, metric='lowest', comparison_type='price')
            if not top_low.empty:
                top_low.to_excel(writer, sheet_name='Top Lowest Prices', index=False)
            
            # Sheet 6: Top Products - Highest Increase
            top_increase = analyzer.identify_top_products(year, month, metric='highest', comparison_type='change')
            if not top_increase.empty:
                top_increase.to_excel(writer, sheet_name='Top Increases', index=False)
            
            # Sheet 7: Top Products - Highest Decrease
            top_decrease = analyzer.identify_top_products(year, month, metric='lowest', comparison_type='change')
            if not top_decrease.empty:
                top_decrease.to_excel(writer, sheet_name='Top Decreases', index=False)
        
        print(f"Excel report saved: {filepath}")
        return filepath
    
    def generate_quick_summary(self, analyzer, year, month):
        """
        Generate a quick summary for display
        """
        summary = analyzer.generate_summary_statistics(year, month)
        
        if not summary:
            return "No data available for the specified period."
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║          QUICK SUMMARY - {year}-{month:02d}                             ║
╚══════════════════════════════════════════════════════════════╝

📊 Total Records: {summary['total_records']}
🏷️  Unique Products: {summary['unique_products']}
🏪 Unique Stores: {summary['unique_stores']}
💰 Average Price: ₱{summary['avg_price_all']}
📈 Price Range: ₱{summary['min_price']} - ₱{summary['max_price']}
📅 Data Period: {summary['date_range']}
"""
        return output

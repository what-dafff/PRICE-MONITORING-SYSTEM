"""
Configuration file for Price Monitoring System
"""

# System Configuration
SYSTEM_NAME = "Price Monitoring System - Iligan City"
VERSION = "1.0.0"

# Location Configuration
CITY = "Iligan City"
COVERAGE_AREAS = ["Iligan City"]

# Data Configuration
DATA_FILE = "price_data.csv"
REPORTS_FOLDER = "reports"
VISUALIZATIONS_FOLDER = "visualizations"

# Data Submission Reminder Configuration
SUBMISSION_DAY = 25  # Day of the month for reminder
REMINDER_DAYS_BEFORE = [7, 3, 1]  # Send reminders 7, 3, and 1 days before deadline

# Analysis Configuration
TOP_PRODUCTS_COUNT = 5  # Number of top products to identify
PREVAILING_PRICE_METHOD = "median"  # Options: "mean", "median", "mode"

# Visualization Configuration
FIGURE_SIZE = (12, 6)
DPI = 300
COLOR_PALETTE = "viridis"

# Product Categories (Basic Necessities)
PRODUCT_CATEGORIES = [
    "Rice",
    "Fish",
    "Meat",
    "Vegetables",
    "Fruits",
    "Eggs",
    "Cooking Oil",
    "Sugar",
    "Salt",
    "Flour"
]

# Store List
STORES = [
    "Store A",
    "Store B", 
    "Store C",
    "Store D",
    "Store E"
]

# 📦 Inventory Management System (IMS)

A comprehensive web-based Inventory Management System that provides an intuitive interface for managing inventory items, tracking pricing information, and generating insightful visualizations.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Feature Descriptions](#feature-descriptions)

## 🎯 Overview

This Inventory Management System is a Proof of Concept (POC) application designed to help users manage their inventory effectively. The system allows you to:

- Manage inventory items with complete information
- Track different pricing strategies (regular, retail, and wholesale prices)
- Monitor stock quantities and expiry dates
- Analyze inventory data through interactive charts and visualizations
- Generate detailed reports for individual items

The application comes pre-loaded with sample data (100 items) so you can explore all features immediately.

## ✨ Features

The application provides the following core functionalities:

1. **📋 View All Items** - Display complete inventory in a table format
2. **📈 Inventory Insights** - Interactive visualizations and analytics dashboard
3. **➕ Add a New Item** - Add new items to inventory with all required details
4. **❌ Remove an Item** - Delete items from inventory
5. **✏️ Update Item Details** - Modify existing item information
6. **🔍 Search for an Item** - Search functionality to find specific items quickly
7. **🗑️ Clear Inventory** - Clear all items from inventory
8. **📊 Item Report** - Generate detailed reports with visualizations for individual items

## 📥 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. Navigate to the project directory:
   ```bash
   cd /home/bacancy/Ravi/POC/IMS
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Starting the Application

1. Run the application:
   ```bash
   streamlit run app.py
   ```

2. Access the application:
   - The application will automatically open in your default web browser
   - If not, navigate to `http://localhost:8501` in your browser

### Application Interface

The application features a clean, modern interface with:
- **Main Title**: "📦 Inventory Management System" with subtitle
- **Sidebar Navigation**: Menu for selecting different operations
- **Main Content Area**: Displays data, forms, and visualizations based on your selection

## 📖 Feature Descriptions

### 1. 📋 View All Items

View your complete inventory in a comprehensive table format. This feature displays all items with their complete information including:
- Item Name
- Price
- Retail Price
- Wholesale Price
- Discount Percentage
- Expiry Date
- Quantity

**How to use:** Select "📋 View All Items" from the sidebar menu.

### 2. 📈 Inventory Insights

Get comprehensive visual analytics of your inventory data through multiple interactive charts:

- **Quantity Distribution Chart** - See how your inventory quantities are distributed across different stock levels
- **Price Trends Chart** - View price variations across all items to identify pricing patterns
- **Price vs Discount Analysis** - Analyze the relationship between item prices and their discount percentages
- **Expiry Date Distribution** - Timeline view of product expiration dates to help manage inventory turnover
- **Retail vs Wholesale Price Comparison** - Compare retail and wholesale prices across all items to analyze pricing margins

**How to use:** Select "📈 Inventory Insights" from the sidebar and scroll through the different visualizations.

### 3. ➕ Add a New Item

Add new items to your inventory with complete information. When adding an item, you need to provide:
- Item Name
- Base Price
- Discount Percentage
- Expiry Date
- Quantity

The system automatically calculates:
- **Retail Price** - 20% markup on base price
- **Wholesale Price** - 20% discount on base price

**How to use:**
1. Select "➕ Add a New Item" from the sidebar
2. Fill in all the required fields
3. Click "✅ Add Item" button
4. Your item will be added to the inventory

### 4. ❌ Remove an Item

Delete items from your inventory that are no longer needed.

**How to use:**
1. Select "❌ Remove an Item" from the sidebar
2. Choose the item you want to remove from the dropdown list
3. Click "🚮 Remove Item" button
4. The item will be removed from your inventory

### 5. ✏️ Update Item Details

Modify existing item information such as price, discount, expiry date, and quantity. When you update the price, the retail and wholesale prices are automatically recalculated.

**Editable Fields:**
- Price
- Discount Percentage
- Expiry Date
- Quantity

**How to use:**
1. Select "✏️ Update Item Details" from the sidebar
2. Choose the item you want to update from the dropdown
3. Modify the desired fields
4. Click "🔄 Update Item" button
5. Your changes will be saved

### 6. 🔍 Search for an Item

Quickly find specific items in your inventory using the search functionality. The search is case-insensitive and supports partial matching.

**How to use:**
1. Select "🔍 Search for an Item" from the sidebar
2. Enter the item name (or part of it) in the search box
3. Click "🔍 Search" button
4. Matching items will be displayed in a table

### 7. 🗑️ Clear Inventory

Remove all items from your inventory at once. This action clears the entire inventory and cannot be undone within the session.

**Warning:** This action will permanently remove all items from your current session.

**How to use:**
1. Select "🗑️ Clear Inventory" from the sidebar
2. Click "⚠️ Clear All Items" button
3. All items will be removed from your inventory

### 8. 📊 Item Report

Generate a detailed report for any specific item in your inventory. The report includes:

**Item Information:**
- Complete item details (name, prices, discount, expiry date, quantity)
- Comprehensive overview of the item's pricing information

**Price Comparison Visualization:**
- Interactive bar chart comparing regular price, retail price, and wholesale price
- Visual representation of pricing strategy and margins

**How to use:**
1. Select "📊 Item Report" from the sidebar
2. Choose an item from the dropdown list
3. View the detailed information and price comparison chart

## 📊 Item Information

Each item in the inventory contains the following information:

- **Name** - Item identifier/name
- **Price** - Base price of the item
- **Retail Price** - Retail selling price (automatically calculated as 20% markup)
- **Wholesale Price** - Wholesale selling price (automatically calculated as 20% discount)
- **Discount (%)** - Discount percentage applied to the item
- **Expiry Date** - Product expiration date
- **Quantity** - Current stock quantity

## 💡 Tips

- The application starts with 100 sample items so you can explore all features immediately
- All changes are saved during your session
- Use the Inventory Insights feature to get a better understanding of your inventory patterns
- The search feature supports partial matching, so you don't need to type the complete item name
- When updating prices, retail and wholesale prices are automatically recalculated

## 📝 Notes

- This is a Proof of Concept (POC) application
- Data is stored in session memory and will be reset when you close the browser
- The application is designed for demonstration and testing purposes

---

**Version:** 1.0.0  
**Status:** Proof of Concept

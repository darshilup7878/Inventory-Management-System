import streamlit as st
import pandas as pd
import altair as alt
import random
from datetime import datetime, timedelta

# Custom CSS
st.markdown(
    """
    <style>
        .title {
            font-size: 40px;
            font-weight: bold;
            color: #4A90E2;
            text-align: center;
        }
        .sidebar .block-container {
            background-color: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
        }
        .css-1aumxhk {padding-top: 0rem;}
    </style>
    """,
    unsafe_allow_html=True
)

# Generate dummy dataset with quantity
def generate_dummy_data(n=100):
    names = [f"Item {i}" for i in range(1, n+1)]
    prices = [round(random.uniform(10, 500), 2) for _ in range(n)]
    retail_prices = [p * 1.2 for p in prices]
    wholesale_prices = [p * 0.8 for p in prices]
    discounts = [round(random.uniform(5, 50), 2) for _ in range(n)]
    expiry_dates = [(datetime.today() + timedelta(days=random.randint(30, 365))).strftime('%Y-%m-%d') for _ in range(n)]
    quantities = [random.randint(1, 500) for _ in range(n)]
    
    return pd.DataFrame({
        "Name": names,
        "Price": prices,
        "Retail Price": retail_prices,
        "Wholesale Price": wholesale_prices,
        "Discount (%)": discounts,
        "Expiry Date": expiry_dates,
        "Quantity": quantities
    })

# ✅ Initialize session state
if "df" not in st.session_state:
    st.session_state.df = generate_dummy_data()

# Use session state dataframe
df = st.session_state.df  # Assign to local variable for ease of use

# Streamlit UI
st.title("📦 Inventory Management System")  
st.subheader("Manage Inventory Effectively with Interactive Insights")

# Sidebar Menu
option = st.sidebar.radio("📌 Select an option:", [
    "📋 View All Items", "📈 Inventory Insights", "➕ Add a New Item", "❌ Remove an Item", 
    "✏️ Update Item Details", "🔍 Search for an Item", "🗑️ Clear Inventory", "📊 Item Report"
])

# Display Inventory
if option == "📋 View All Items":
    st.dataframe(df, use_container_width=True)

# Generate item report with visualization
elif option == "📊 Item Report":
    selected_item = st.selectbox("📌 Select an Item:", df["Name"].tolist())
    if selected_item:
        item_data = df[df["Name"] == selected_item].iloc[0]
        st.write("### 📜 Item Report")
        st.write(f"**Name:** {item_data['Name']}")
        st.write(f"**Price:** ${item_data['Price']}")
        st.write(f"**Retail Price:** ${item_data['Retail Price']}")
        st.write(f"**Wholesale Price:** ${item_data['Wholesale Price']}")
        st.write(f"**Discount:** {item_data['Discount (%)']}%")
        st.write(f"**Expiry Date:** {item_data['Expiry Date']}")
        st.write(f"**Quantity:** {item_data['Quantity']} units")
        st.write("A comprehensive overview of the selected item's details and pricing information.")
        
        
        # Bar chart for price comparison
        price_data = pd.DataFrame({
            "Category": ["Retail Price", " Price", "Wholesale Price"],
            "Value": [item_data['Price'], item_data['Retail Price'], item_data['Wholesale Price']]
        })
        
        st.write("### 💰 Price Comparison")
        chart = alt.Chart(price_data).mark_bar().encode(
            x=alt.X("Category", sort=None),
            y="Value",
            color="Category"
        ).properties(width=600, height=400)
        st.altair_chart(chart, use_container_width=True)
        st.write("Visual comparison of regular, retail, and wholesale prices showing the pricing strategy for this item.")

# Inventory insights with visualization
elif option == "📈 Inventory Insights":
    st.write("####  🎯  Inventory Insights")
    
    
    # Quantity distribution chart
    st.write("#### 📦 Quantity Distribution")
    quantity_chart = alt.Chart(df).mark_bar().encode(
        x=alt.X("Quantity", bin=alt.Bin(maxbins=20)),
        y="count()",
        tooltip=["count()"]
    ).properties(width=600, height=400)
    st.altair_chart(quantity_chart, use_container_width=True)
    st.write("Histogram showing the distribution of stock levels across all items, helping identify common inventory ranges.")

    # Discount distribution chart
    st.write("#### 📈 Price Trends of Items")
    price_trend_chart = alt.Chart(df).mark_line().encode(
        x="Name:N",    
        y="Price:Q",
        tooltip=["Name", "Price"]
    ).properties(width=800, height=400)
    st.altair_chart(price_trend_chart, use_container_width=True)
    st.write("Line chart displaying price variations across different items to identify pricing patterns and outliers.")
        
    # Price distribution chart
    st.write("#### 🔍 Price vs Discount Analysis")
    scatter_chart = alt.Chart(df).mark_circle(size=80).encode(
        x="Price",
        y="Discount (%)",
        color="Name",
        tooltip=["Name", "Price", "Discount (%)"]
    ).properties(width=600, height=400)
    st.altair_chart(scatter_chart, use_container_width=True)
    st.write("Scatter plot showing the relationship between item prices and their discount percentages to optimize pricing strategy.")

        
    # Expiry date distribution chart
    st.write("#### ⏳ Expiry Date Distribution")
    expiry_hist = alt.Chart(df).mark_bar().encode(
        x=alt.X("Expiry Date:T", bin=True),
        y="count()",
        tooltip=["count()"]
    ).properties(width=600, height=400)
    st.altair_chart(expiry_hist, use_container_width=True)
    st.write("Timeline view of product expiration dates to help manage inventory turnover and prevent wastage.")

    st.write("### 📊 Retail vs Wholesale Price Distribution")
    price_comparison_chart = alt.Chart(df).mark_bar().encode(
        x="Name:N",
        y="Retail Price:Q",
        color=alt.value("#4A90E2"),
        tooltip=["Name", "Retail Price", "Wholesale Price"]
    ).properties(width=800, height=400) + alt.Chart(df).mark_bar().encode(
        x="Name:N",
        y="Wholesale Price:Q",
        color=alt.value("#E24A4A"),
        tooltip=["Name", "Retail Price", "Wholesale Price"]
    ).properties(width=800, height=400)
    st.altair_chart(price_comparison_chart, use_container_width=True)
    st.write("Comparative view of retail and wholesale prices across all items to analyze pricing margins and profitability.")

# Add New Item
elif option == "➕ Add a New Item":
    name = st.text_input("📌 Enter Item Name:")
    price = st.number_input("💰 Enter Price:", min_value=0.0)
    retail_price = price * 1.2
    wholesale_price = price * 0.8
    discount = st.number_input("🎯 Enter Discount (%):", min_value=0.0, max_value=100.0)
    expiry_date = st.date_input("📅 Select Expiry Date:")
    quantity = st.number_input("📦 Enter Quantity:", min_value=1, step=1)

    if st.button("✅ Add Item"):
        new_data = pd.DataFrame([{
            "Name": name,
            "Price": price,
            "Retail Price": retail_price,
            "Wholesale Price": wholesale_price,
            "Discount (%)": discount,
            "Expiry Date": expiry_date.strftime('%Y-%m-%d'),
            "Quantity": quantity
        }])
        
        st.session_state.df = pd.concat([st.session_state.df, new_data], ignore_index=True)
        st.success("🎉 Item Added Successfully!")

# Remove Item
elif option == "❌ Remove an Item":
    item_to_remove = st.selectbox("🗑️ Select Item to Remove:", st.session_state.df["Name"].tolist())
    if st.button("🚮 Remove Item"):
        st.session_state.df = st.session_state.df[st.session_state.df["Name"] != item_to_remove]
        st.success("✅ Item Removed Successfully!")

# Update Item Details
elif option == "✏️ Update Item Details":
    item_to_update = st.selectbox("✏️ Select Item to Update:", st.session_state.df["Name"].tolist())
    new_price = st.number_input("💰 Enter New Price:", min_value=0.0)
    new_discount = st.number_input("🎯 Enter New Discount (%):", min_value=0.0, max_value=100.0)
    new_expiry = st.date_input("📅 Select New Expiry Date:")
    new_quantity = st.number_input("📦 Enter New Quantity:", min_value=1, step=1)

    if st.button("🔄 Update Item"):
        st.session_state.df.loc[st.session_state.df["Name"] == item_to_update, ["Price", "Retail Price", "Wholesale Price", "Discount (%)", "Expiry Date", "Quantity"]] = [
            new_price, new_price * 1.2, new_price * 0.8, new_discount, new_expiry.strftime('%Y-%m-%d'), new_quantity
        ]
        st.success("✅ Item Updated Successfully!")

# Search for an Item
elif option == "🔍 Search for an Item":
    search_term = st.text_input("🔎 Enter Item Name to Search:")
    if st.button("🔍 Search"):
        search_result = df[df["Name"].str.contains(search_term, case=False, na=False)]
        st.dataframe(search_result, use_container_width=True)

# Clear Inventory
elif option == "🗑️ Clear Inventory":
    if st.button("⚠️ Clear All Items"):
        st.session_state.df = pd.DataFrame(columns=["Name", "Price", "Retail Price", "Wholesale Price", "Discount (%)", "Expiry Date", "Quantity"])
        st.success("🚨 Inventory Cleared!")
        st.dataframe(st.session_state.df, use_container_width=True)




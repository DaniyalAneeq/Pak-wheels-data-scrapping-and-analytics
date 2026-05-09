import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from pathlib import Path

# Set page configuration
st.set_page_config(
    page_title="PakWheels Car Data Analysis",
    page_icon="🚗",
    layout="wide"
)

# Load data with proper path handling
data_path = Path(__file__).parent.parent.parent / "data" / "processed" / "pak_cars_clean.csv"

try:
    df = pd.read_csv(data_path)
except FileNotFoundError:
    st.error(f"Data file not found at {data_path}. Please run the scraper first.")
    st.stop()

st.title("🚗 PakWheels Car Data Analysis")
st.markdown("Interactive dashboard for analyzing vehicle listings from PakWheels")

# Add Brand column
df["Brand"] = df["Car Name"].str.split().str[0]

# Sidebar filters
st.sidebar.header("🔍 Filter Options")

# City filter
if "City" in df.columns:
    cities = df["City"].unique()
    selected_cities = st.sidebar.multiselect("Select City:", cities, default=cities)
    df = df[df["City"].isin(selected_cities)]

# Fuel filter
if "Fuel" in df.columns:
    fuel_types = df["Fuel"].unique()
    selected_fuel = st.sidebar.multiselect("Select Fuel Type:", fuel_types, default=fuel_types)
    df = df[df["Fuel"].isin(selected_fuel)]

# Year filter
if "Year" in df.columns:
    min_year, max_year = int(df["Year"].min()), int(df["Year"].max())
    selected_years = st.sidebar.slider("Year Range:", min_year, max_year, (min_year, max_year))
    df = df[(df["Year"] >= selected_years[0]) & (df["Year"] <= selected_years[1])]

# Display metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Cars", len(df))
with col2:
    st.metric("Average Price", f"PKR {df['Price'].mean():,.0f}")
with col3:
    st.metric("Brands", df["Brand"].nunique())
with col4:
    st.metric("Cities", df["City"].nunique() if "City" in df.columns else "N/A")

st.divider()

# Top 10 Car Brands
st.header("📊 Top 10 Car Brands")
brand_count = df["Brand"].value_counts().head(10)
fig = px.bar(x=brand_count.index, y=brand_count.values,
             labels={'x': 'Brand', 'y': 'Count'},
             title="Most Listed Car Brands")
st.plotly_chart(fig, use_container_width=True)

# Average Price by Brand
st.header("💰 Average Price by Brand")
avg_price = df.groupby("Brand")["Price"].mean().sort_values(ascending=False).head(10)
fig = px.bar(x=avg_price.index, y=avg_price.values,
             labels={'x': 'Brand', 'y': 'Average Price (PKR)'},
             title="Top 10 Brands by Average Price")
st.plotly_chart(fig, use_container_width=True)

# Two column layout
col1, col2 = st.columns(2)

with col1:
    st.header("⛽ Fuel Type Distribution")
    fuel_count = df["Fuel"].value_counts()
    fig = px.pie(values=fuel_count.values, names=fuel_count.index,
                 title="Fuel Type Distribution")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.header("⚙️ Transmission Count")
    trans_count = df["Transmission"].value_counts()
    fig = px.bar(x=trans_count.index, y=trans_count.values,
                 labels={'x': 'Transmission', 'y': 'Count'},
                 title="Manual vs Automatic")
    st.plotly_chart(fig, use_container_width=True)

# Year vs Price Scatter Plot
st.header("📈 Year vs Price Analysis")
fig = px.scatter(df, x="Year", y="Price", color="Fuel", size="CC" if "CC" in df.columns else None,
                 hover_data=["Car Name", "Brand"],
                 title="Vehicle Year vs Price (colored by Fuel Type)")
st.plotly_chart(fig, use_container_width=True)

# Data table
st.header("📋 Raw Data")
st.dataframe(df, use_container_width=True)

# Footer
st.divider()
st.markdown("**Data Source:** PakWheels.com | **Dashboard:** Built with Streamlit")

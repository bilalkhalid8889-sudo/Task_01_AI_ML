import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

st.set_page_config(page_title="Used Car Price Dashboard", page_icon="🚗", layout="wide")

DATA_PATH = Path(__file__).parent.parent / "dataset" / "vehicles_cleaned_sample.csv"
NUM_COLS = ["price_usd", "model_year", "odometer_miles"]


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


def show(fig):
    st.pyplot(fig)
    plt.close(fig)


df = load_data()

st.title("🚗 Used Car Price Dashboard")
st.caption("Devixo Solutions AI/ML Internship | Task 01 | Craigslist used cars (50,000-row cleaned sample)")

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")

selected_brands = st.sidebar.multiselect("Manufacturer", sorted(df["manufacturer"].unique()))
selected_fuel = st.sidebar.multiselect("Fuel type", sorted(df["fuel"].unique()))

price_min, price_max = int(df["price_usd"].min()), int(df["price_usd"].max())
price_range = st.sidebar.slider("Price (USD)", price_min, price_max, (price_min, price_max))

year_min, year_max = int(df["model_year"].min()), int(df["model_year"].max())
year_range = st.sidebar.slider("Model year", year_min, year_max, (year_min, year_max))

# ---------- Apply filters ----------
filtered = df[df["price_usd"].between(*price_range) & df["model_year"].between(*year_range)]
if selected_brands:
    filtered = filtered[filtered["manufacturer"].isin(selected_brands)]
if selected_fuel:
    filtered = filtered[filtered["fuel"].isin(selected_fuel)]

if filtered.empty:
    st.warning("No cars match these filters. Try widening them.")
    st.stop()

# ---------- KPIs ----------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total records", f"{len(filtered):,}")
col2.metric("Total columns", df.shape[1])
col3.metric("Average price", f"${filtered['price_usd'].mean():,.0f}")
col4.metric("Median price", f"${filtered['price_usd'].median():,.0f}")

# ---------- Tabs ----------
tab_sum, tab_dist, tab_rel, tab_cat = st.tabs(["Summary", "Distributions", "Relationships", "Categories"])

with tab_sum:
    st.subheader("Summary statistics")
    st.dataframe(filtered[NUM_COLS].describe().round(1))

    st.subheader("Key insights (update with your filters)")
    top_brand = filtered["manufacturer"].value_counts().drop("Unknown", errors="ignore")
    corr_value = filtered["price_usd"].corr(filtered["odometer_miles"])
    st.markdown(f"- The **mean price (${filtered['price_usd'].mean():,.0f})** and **median price (${filtered['price_usd'].median():,.0f})** differ because a few expensive cars pull the average up.")
    if not top_brand.empty:
        st.markdown(f"- The most listed brand is **{top_brand.index[0]}** with **{top_brand.iloc[0]:,}** cars.")
    st.markdown(f"- The correlation between price and odometer is **{corr_value:.2f}**. A negative value means more miles, lower price.")
    st.markdown(f"- The typical car is from **{int(filtered['model_year'].median())}** and has about **{filtered['odometer_miles'].median():,.0f} miles**.")

    st.subheader("Data preview")
    st.dataframe(filtered.head(100))

with tab_dist:
    left, right = st.columns(2)
    with left:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(filtered["price_usd"], bins=40, kde=True, color="steelblue", ax=ax)
        ax.set_title("Distribution of Prices")
        ax.set_xlabel("Price (USD)")
        ax.set_ylabel("Number of Cars")
        show(fig)
    with right:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(filtered["odometer_miles"], bins=40, color="darkorange", ax=ax)
        ax.set_title("Distribution of Odometer Readings")
        ax.set_xlabel("Odometer (miles)")
        ax.set_ylabel("Number of Cars")
        show(fig)

with tab_rel:
    left, right = st.columns(2)
    with left:
        scatter_data = filtered.sample(min(3000, len(filtered)), random_state=42)
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=scatter_data, x="odometer_miles", y="price_usd", alpha=0.4, color="purple", ax=ax)
        ax.set_title("Price vs Odometer")
        ax.set_xlabel("Odometer (miles)")
        ax.set_ylabel("Price (USD)")
        show(fig)
    with right:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.heatmap(filtered[NUM_COLS + ["image_count"]].corr(), annot=True, cmap="coolwarm",
                    vmin=-1, vmax=1, linewidths=0.5, ax=ax)
        ax.set_title("Correlation Heatmap")
        show(fig)

with tab_cat:
    left, right = st.columns(2)
    with left:
        top10 = filtered["manufacturer"].value_counts().drop("Unknown", errors="ignore").head(10).index
        avg_price = (filtered[filtered["manufacturer"].isin(top10)]
                     .groupby("manufacturer")["price_usd"].mean().sort_values(ascending=False))
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.barplot(x=avg_price.index, y=avg_price.values, color="steelblue", ax=ax)
        ax.set_title("Average Price of the Most Listed Brands")
        ax.set_xlabel("Manufacturer")
        ax.set_ylabel("Average Price (USD)")
        ax.tick_params(axis="x", rotation=45)
        show(fig)
    with right:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.countplot(data=filtered, x="fuel", order=filtered["fuel"].value_counts().index, color="teal", ax=ax)
        ax.set_title("Number of Cars by Fuel Type")
        ax.set_xlabel("Fuel Type")
        ax.set_ylabel("Number of Cars")
        show(fig)

    top_bodies = filtered["body_type"].value_counts().drop("Unknown", errors="ignore").head(6).index
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.boxplot(data=filtered[filtered["body_type"].isin(top_bodies)], x="body_type", y="price_usd",
                order=top_bodies, color="lightcoral", ax=ax)
    ax.set_title("Price Spread by Body Type")
    ax.set_xlabel("Body Type")
    ax.set_ylabel("Price (USD)")
    show(fig)
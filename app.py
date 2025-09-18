import streamlit as st
import pandas as pd
import plotly.express as px

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("data.csv", parse_dates=["Tanggal"])
    return df

df = load_data()

# Sidebar
st.sidebar.title("📊 Dashboard Penjualan")
kategori_filter = st.sidebar.multiselect(
    "Pilih Kategori", options=df["Kategori"].unique(), default=df["Kategori"].unique()
)

#Filter data
filtered_df = df[df["Kategori"].isin(kategori_filter)]

# Main Dashboard
st.title("📈 Dashboard Analisis Penjualan")

st.metric("Total Penjualan", f"Rp {filtered_df['Penjualan'].sum():,.0f}")
st.metric("Total Profit", f"Rp {filtered_df['Profit'].sum():,.0f}")

# Line Chart
fig_line = px.line(
    filtered_df,
    x="Tanggal",
    y="Penjualan",
    color="Kategori",
    title="Tren Penjualan Harian"
)
st.plotly_chart(fig_line, use_container_width=True)

# Bar Chart
# fig_bar = px.bar(
#     filtered_df.groupby("Kategori", as_index=False).sum(),
#     x="Kategori",
#     y="Penjualan",
#     title="Penjualan per Kategori",
#     text="Penjualan"
# )
df_grouped = filtered_df.groupby("Kategori", as_index=False)[["Penjualan", "Profit"]].sum()

fig_bar = px.bar(
    df_grouped,
    x="Kategori",
    y="Penjualan",
    title="Penjualan per Kategori",
    text="Penjualan"
)

st.plotly_chart(fig_bar, use_container_width=True)

# Show raw data
with st.expander("📋 Lihat Data Mentah"):
    st.dataframe(filtered_df)

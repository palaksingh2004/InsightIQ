import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="InsightIQ", layout="wide")
NEEDED = ["order_id", "customer_unique_id", "date", "category", "region", "price"]

@st.cache_data
def load(source):
    return pd.read_csv(source)

# Dynamic input: use the uploaded file, otherwise the project data
uploaded = st.sidebar.file_uploader("Upload new sales data (CSV)", type="csv")
try:
    df = load(uploaded if uploaded else "data/sales_clean.csv")
except Exception:
    st.error("This file could not be read. Upload a comma-separated CSV file.")
    st.stop()

# Check and clean whatever comes in
df.columns = df.columns.str.strip().str.lower()
missing = [c for c in NEEDED if c not in df.columns]
if missing:
    st.error("The file is missing these columns: " + ", ".join(missing))
    st.stop()
rows = len(df)
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df = df.dropna(subset=["order_id", "date", "price"])
df = df.fillna({"category": "unknown", "region": "unknown"})

st.title("InsightIQ: Sales Analytics")
st.caption("Uploaded data." if uploaded else "Olist Brazil, delivered orders only. Revenue excludes freight (BRL).")
if rows > len(df):
    st.warning(f"{rows - len(df):,} rows with a missing or invalid order ID, date or price were skipped.")

picked = st.sidebar.multiselect("Region", sorted(df["region"].astype(str).unique()))
if picked:
    df = df[df["region"].astype(str).isin(picked)]
cats = st.sidebar.multiselect("Category", sorted(df["category"].astype(str).unique()))
if cats:
    df = df[df["category"].astype(str).isin(cats)]
if df.empty:
    st.info("No valid rows to show.")
    st.stop()

a, b, c = st.columns(3)
revenue = df["price"].sum()
a.metric("Revenue", f"R$ {revenue / 1e6:,.2f}M" if revenue >= 1e6 else f"R$ {revenue:,.0f}")
b.metric("Orders", f"{df['order_id'].nunique():,}")
c.metric("Customers", f"{df['customer_unique_id'].nunique():,}")

monthly = df.groupby(df["date"].dt.to_period("M").dt.to_timestamp())["price"].sum().reset_index()
st.plotly_chart(px.line(monthly, x="date", y="price", markers=True, title="Monthly sales (first and last months may be incomplete)"))

left, right = st.columns(2)
top = df.groupby("category")["price"].sum().nlargest(10).sort_values().reset_index()
left.plotly_chart(px.bar(top, x="price", y="category", orientation="h", title="Top 10 categories"))
reg = df.groupby("region")["price"].sum().sort_values().reset_index()
right.plotly_chart(px.bar(reg, x="price", y="region", orientation="h", title="Sales by region"))

st.subheader("Key insights")
best = monthly.loc[monthly["price"].idxmax()]
repeat = (df.groupby("customer_unique_id")["order_id"].nunique() > 1).mean()
total = max(revenue, 1)
st.markdown(f"""
- **Top category:** {top.iloc[-1]['category']} ({top.iloc[-1]['price'] / total:.1%} of revenue)
- **Top region:** {reg.iloc[-1]['region']} ({reg.iloc[-1]['price'] / total:.1%} of revenue)
- **Best month:** {best['date']:%B %Y}
- **Repeat customers:** {repeat:.1%}
- **Average order value:** R\\$ {revenue / df['order_id'].nunique():,.2f}
""")
st.subheader("Business recommendations")
series = monthly.set_index("date")["price"].asfreq("MS", fill_value=0)
previous = series.iloc[-6:-3].sum()
if len(series) >= 6 and previous > 0:
    change = series.iloc[-3:].sum() / previous - 1
    st.write(f"Revenue in the last 3 months vs the 3 before: **{change:+.1%}**")
    if change < -0.05:
        st.markdown("- Sales are falling: check which categories dropped and test targeted offers.")
    elif change > 0.05:
        st.markdown("- Sales are growing: plan extra stock for the best-selling categories.")
    else:
        st.markdown("- Sales are stable: focus on getting existing customers to order again.")
else:
    st.write("At least 6 months of data is needed to judge the trend.")

if repeat < 0.10:
    st.markdown("- Few customers return: try follow-up emails or a second-order discount.")
st.markdown(f"- Keep **{top.iloc[-1]['category']}** well stocked, as it earns the most.")
if len(reg) > 1:
    st.markdown(f"- Test marketing in **{reg.iloc[0]['region']}**, the lowest-selling region.")
    
st.download_button("Download filtered data (CSV)",
                   df.to_csv(index=False).encode("utf-8"),
                   "filtered_sales.csv", "text/csv")
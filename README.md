# InsightIQ: Business Intelligence & Sales Analytics
**Live App Link:** https://insightiq-palaksingh.streamlit.app/

Week 1 of a data analytics internship, using the Olist Brazilian E-Commerce dataset.

## Features
- Revenue, orders and customer KPIs
- Monthly sales, top categories and region charts
- Region and category filters
- CSV upload that updates the dashboard
- Rule-based insights and business recommendations
- Download of filtered data

## Key findings
- Revenue: R$ 13.2M from 96,478 delivered orders
- Top category: health_beauty
- Southeast brings about 65% of revenue
- Only 3% of customers ordered more than once

## Tech stack
Python, Pandas, Jupyter, SQLite, Matplotlib, Plotly, Streamlit, Power BI

## Folders
- `data/` cleaned dataset
- `notebooks/` data check, cleaning, SQL and charts
- `reports/` plan, data dictionary, insights, charts and Power BI file

## Run
1. `pip install -r requirements.txt jupyter matplotlib`
2. Put the five Olist CSV files in `data/`
3. Open the notebook and choose Run All
4. `streamlit run app.py`

## CSV upload format
The file needs these columns:
`order_id, customer_unique_id, date, category, region, price`

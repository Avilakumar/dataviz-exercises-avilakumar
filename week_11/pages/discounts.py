
import streamlit as st
from utils import load_data

# Load the Superstore dataset
df = load_data()

st.title('Are discounts hurting profitability?')
st.caption('Understanding the relationship between discounts, sales and profit.')

# Calculate discount metrics
total_sales = df['sales'].sum()

discounted_sales = df.loc[
    df['discount'] > 0, 'sales'
].sum()

discount_share = discounted_sales / total_sales

# Profit margin: discounted vs full-price order lines
discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]

discounted_margin = discounted['profit'].sum() / discounted['sales'].sum()
full_price_margin = full_price['profit'].sum() / full_price['sales'].sum()

# Count loss-making order lines
loss_lines = (df['profit'] < 0).sum()

# Display three KPI cards
c1, c2, c3 = st.columns(3)

c1.metric(
    'Share of sales discounted',
    f'{discount_share:.1%}',
    border=True
)

c2.metric(
    'Discounted vs full-price margin',
    f'{discounted_margin:.1%} vs {full_price_margin:.1%}',
    border=True
)

c3.metric(
    'Loss-making order lines',
    f'{loss_lines:,}',
    border=True
)

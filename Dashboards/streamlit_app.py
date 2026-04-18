import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------- CONFIG --------------------
st.set_page_config(page_title="Customer Churn Analytics", layout="wide")

# -------------------- CLEAN LIGHT THEME --------------------
st.markdown("""
<style>
.stApp { background-color: white; }
.block-container { padding-top: 1rem; }
h1, h2, h3, h4, h5, h6, p, span, div { color: black !important; }
</style>
""", unsafe_allow_html=True)

# -------------------- CARD --------------------
def card():
    st.markdown("""
    <div style="background-color:#f9f9f9;
                padding:18px;
                border-radius:10px;
                box-shadow:0px 2px 8px rgba(0,0,0,0.08);
                margin-bottom:20px;">
    """, unsafe_allow_html=True)

def end_card():
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------- LOAD DATA --------------------
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
csv_path = BASE_DIR / "Data" / "Churn_data.csv"

df = pd.read_csv(csv_path)

# -------------------- FIX COLUMNS --------------------
df['ActivityStatus'] = df['IsActiveMember'].map({1: 'Active', 0: 'Inactive'})
df['Customer Type'] = df['HighValue'].map({1: 'High Value', 0: 'Standard Customer'})
df['Churn Status'] = df['Exited'].map({1: 'Churned', 0: 'Retained'})

# -------------------- SIDEBAR --------------------
st.sidebar.title("Filters")

geo = st.sidebar.multiselect("Geography", df['Geography'].unique(), default=df['Geography'].unique())
age = st.sidebar.multiselect("Age Group", df['AgeGroup'].unique(), default=df['AgeGroup'].unique())
balance = st.sidebar.multiselect("Balance Segment", df['BalanceSegment'].unique(), default=df['BalanceSegment'].unique())
activity = st.sidebar.multiselect("Activity Status", df['ActivityStatus'].unique(), default=df['ActivityStatus'].unique())

filtered_df = df[
    (df['Geography'].isin(geo)) &
    (df['AgeGroup'].isin(age)) &
    (df['BalanceSegment'].isin(balance)) &
    (df['ActivityStatus'].isin(activity))
]

# -------------------- TITLE --------------------
st.title("Customer Churn Intelligence Dashboard")

# -------------------- KPI --------------------
card()
col1, col2, col3, col4 = st.columns(4)

churn_rate = round(filtered_df['Exited'].mean() * 100, 2)
total_customers = filtered_df.shape[0]
churned = filtered_df['Exited'].sum()
high_value_pct = round(filtered_df['HighValue'].mean() * 100, 2)

col1.metric("Churn Rate (%)", f"{churn_rate}%")
col2.metric("Total Customers", total_customers)
col3.metric("Customers Churned", churned)
col4.metric("High Value (%)", f"{high_value_pct}%")
end_card()

# -------------------- DATA --------------------
with st.expander("View Dataset"):
    st.dataframe(filtered_df)

# -------------------- TABS --------------------
tab1, tab2, tab3 = st.tabs([
    "Executive Overview",
    "Segmentation Analysis",
    "Revenue & Risk Analysis"
])

# ==================== PAGE 1 ====================
with tab1:

    card()
    st.subheader("Regional Distribution of Customer Churn")
    geo_df = filtered_df.groupby('Geography')['Exited'].mean().reset_index()
    fig = px.bar(geo_df, x='Geography', y='Exited', color='Geography')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    card()
    st.subheader("Customer Churn Across Age Segments")
    age_df = filtered_df.groupby('AgeGroup')['Exited'].mean().reset_index()
    fig = px.bar(age_df, x='AgeGroup', y='Exited', color='AgeGroup')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    card()
    st.subheader("Churn Behavior Across Account Balance Segments")
    bal_df = filtered_df.groupby('BalanceSegment')['Exited'].mean().reset_index()
    fig = px.bar(bal_df, x='BalanceSegment', y='Exited', color='BalanceSegment')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    card()
    st.subheader("Customer Value Segmentation")
    val_df = filtered_df['Customer Type'].value_counts().reset_index()
    val_df.columns = ['Customer Type', 'Count']
    fig = px.pie(val_df, names='Customer Type', values='Count')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    # NEW VISUAL
    card()
    st.subheader("Churn Rate by Gender")
    gender_df = filtered_df.groupby('Gender')['Exited'].mean().reset_index()
    fig = px.bar(gender_df, x='Gender', y='Exited', color='Gender')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

# ==================== PAGE 2 ====================
with tab2:

    card()
    st.subheader("Churn Intensity Across Geography and Age Segments")
    pivot = filtered_df.pivot_table(values='Exited', index='Geography', columns='AgeGroup', aggfunc='mean')
    fig = px.imshow(pivot, text_auto=True)
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    card()
    st.subheader("Impact of Customer Engagement on Churn")
    act_df = filtered_df.groupby('ActivityStatus')['Exited'].mean().reset_index()
    fig = px.bar(act_df, x='ActivityStatus', y='Exited', color='ActivityStatus')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    card()
    st.subheader("Customer Distribution by Geography and Balance Segment")
    dist_df = filtered_df.groupby(['Geography','BalanceSegment']).size().reset_index(name='Count')
    fig = px.bar(dist_df, x='Geography', y='Count', color='BalanceSegment', barmode='stack')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    # NEW VISUAL
    card()
    st.subheader("Churn Rate by Tenure Group")
    tenure_df = filtered_df.groupby('TenureGroup')['Exited'].mean().reset_index()
    fig = px.line(tenure_df, x='TenureGroup', y='Exited', markers=True)
    st.plotly_chart(fig, use_container_width=True)
    end_card()

# ==================== PAGE 3 ====================
with tab3:

    card()
    st.subheader("Churn Comparison by Customer Value")
    hv_df = filtered_df.groupby('Customer Type')['Exited'].mean().reset_index()
    fig = px.bar(hv_df, x='Customer Type', y='Exited', color='Customer Type')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    card()
    st.subheader("Estimated Revenue at Risk Due to Customer Churn")
    risk_df = filtered_df[filtered_df['Exited']==1].groupby('BalanceSegment')['Balance'].sum().reset_index()
    fig = px.bar(risk_df, x='BalanceSegment', y='Balance', color='BalanceSegment')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    # NEW VISUAL
    card()
    st.subheader("Average Balance: Churned vs Retained Customers")
    avg_df = filtered_df.groupby('Churn Status')['Balance'].mean().reset_index()
    fig = px.bar(avg_df, x='Churn Status', y='Balance', color='Churn Status')
    st.plotly_chart(fig, use_container_width=True)
    end_card()

    card()
    st.subheader("Top High-Risk Customer Segments")
    risk_table = filtered_df.groupby(['Geography','AgeGroup'])['Exited'].mean().reset_index()
    risk_table = risk_table.sort_values(by='Exited', ascending=False).head(10)
    st.dataframe(risk_table)
    end_card()

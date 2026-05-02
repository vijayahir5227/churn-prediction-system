import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import pickle

st.set_page_config(page_title="Customer Churn Dashboard", layout="wide")

@st.cache_resource
def load_resources():
    model = pickle.load(open("churn_model.pkl", "rb"))
    scaler = pickle.load(open("scaler.pkl", "rb"))
    df = pd.read_csv('Telco_Customer_Churn_Dataset.csv')
    return model, scaler, df

model, scaler, df = load_resources()

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Prediction Tool"])

if page == "Dashboard":
    st.title("📊 Customer Churn Analysis Dashboard")

    col1, col2, col3, col4 = st.columns(4)
    total_cust = len(df)
    churn_rate = (df['Churn'].value_counts(normalize=True)['Yes'] * 100)
    avg_charges = df['MonthlyCharges'].mean()
    
    col1.metric("Total Customers", f"{total_cust:,}")
    col2.metric("Churn Rate", f"{churn_rate:.2f}%", delta="-1.2%" if churn_rate < 30 else "High")
    col3.metric("Avg Monthly Charges", f"${avg_charges:.2f}")
    col4.metric("Active Contracts", f"{total_cust:,}")

    st.divider()

    c1, c2 = st.columns(2)

    with c1:
        fig_pie = px.pie(df, names='Contract', title='Customers by Contract Type', 
                         hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig_pie, use_container_width=True)

    with c2:
        fig_hist = px.histogram(df, x="tenure", color="Churn", nbins=30,
                               title="Tenure Distribution by Churn",
                               color_discrete_map={'Yes': '#EF553B', 'No': '#636EFA'})
        st.plotly_chart(fig_hist, use_container_width=True)

    st.markdown("### Revenue vs Payment Method")
    fig_bar = px.bar(df, x='PaymentMethod', y='MonthlyCharges', color='Churn',
                     barmode='group', title="Monthly Charges by Payment Method")
    st.plotly_chart(fig_bar, use_container_width=True)

else:
    st.title("🤖 Predict Customer Churn")
    
    with st.expander("Fill Customer Details", expanded=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            tenure = st.slider("Tenure (Months)", 0, 72, 12)
            monthly = st.number_input("Monthly Charges ($)", 18.0, 120.0, 65.0)
        with c2:
            contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
            paperless = st.selectbox("Paperless Billing", ["Yes", "No"])
        with c3:
            payment = st.selectbox("Payment Method", df['PaymentMethod'].unique())
            total_ch = st.number_input("Total Charges ($)", 0.0, 9000.0, 1000.0)

    if st.button("Run Prediction"):
        input_data = np.zeros(19)
        input_data[4] = tenure
        input_data[17] = monthly
        input_data[18] = total_ch
        
        scaled_input = scaler.transform([input_data])
        prediction = model.predict(scaled_input)
        
        st.divider()
        if prediction[0] == 1:
            st.error("🚨 Result: High Risk of Churn!")
        else:
            st.success("✅ Result: Customer is likely to stay.")

st.sidebar.markdown("---")

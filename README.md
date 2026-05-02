# 📊 Telco Customer Churn Prediction & Analytics

This project focuses on predicting customer churn in the telecom industry using **Machine Learning**. It provides a dual-solution: a data-driven **Dashboard** for business insights and an AI-powered **Prediction Tool** for identifying at-risk customers.



---

## ✨ Key Features

*   **Interactive Dashboard:** PowerBI-inspired visualization using Plotly for deep-dive analysis of customer demographics and behavior[cite: 1].
*   **ML Prediction Engine:** Utilizes a **Random Forest Classifier** to predict churn with high precision[cite: 1].
*   **Real-time Analytics:** Track key performance indicators (KPIs) like Overall Churn Rate, Average Monthly Charges, and Customer Tenure[cite: 1].
*   **Actionable Insights:** Identify which factors (Contract type, Payment method, etc.) most influence a customer's decision to leave[cite: 1].

---

## 🏗️ Project Structure

```text
├── Telco_Customer_Churn_Dataset.csv   # Customer dataset used for training
├── model_trainer.py                   # Script to process data and train the ML model
├── app.py                             # Streamlit web application (UI)
├── churn_model.pkl                    # Saved Random Forest model
├── scaler.pkl                         # Saved StandardScaler for data normalization
├── requirements.txt                   # List of required Python libraries
└── README.md                          # Project documentation
```

---

## 🛠️ Tech Stack

*   **Language:** Python
*   **Data Analysis:** Pandas, NumPy
*   **Visualization:** Plotly, Seaborn, Matplotlib
*   **Machine Learning:** Scikit-learn (Random Forest)
*   **Web Framework:** Streamlit

---

## 🚀 How to Run the Project

### 1. Prerequisites
Make sure you have Python installed. Then, install the required libraries:
```bash
pip install -r requirements.txt
```

### 2. Train the Model
First, run the trainer script to process the data and generate the model files:
```bash
python model_trainer.py
```

### 3. Start the Web App
Launch the interactive dashboard and prediction tool:
```bash
streamlit run app.py
```

---

## 📈 Model Performance

The predictive model achieved an **Accuracy of 79%**[cite: 1].



### **Key Findings:**
*   **Tenure:** Customers with shorter tenure (less than 12 months) are at a much higher risk of churning[cite: 1].
*   **Contracts:** Month-to-month contracts show significantly higher churn compared to long-term commitments[cite: 1].
*   **Charges:** High monthly charges correlate strongly with increased churn rates[cite: 1].

---

## 💡 Business Recommendations

*   **Incentives:** Provide discounts or loyalty rewards to customers approaching their 1-year mark to increase retention[cite: 1].
*   **Contract Migration:** Encourage month-to-month customers to switch to annual plans through targeted marketing[cite: 1].
*   **Support:** Improve technical support for Fiber Optic users, as this segment shows higher-than-average churn[cite: 1].

---

## 📝 License
Distributed under the MIT License. See `LICENSE` for more information.

---

**Built with ❤️ using Python & Streamlit.**
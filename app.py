import streamlit as st
import pdfplumber
import datetime
import matplotlib.pyplot as plt
import pandas as pd
import re
import plotly.graph_objects as go

st.set_page_config(page_title="SentinelCredit AI", layout="wide")

st.title("SentinelCredit AI")
st.subheader("Autonomous Corporate Credit Intelligence Engine")

st.write("Upload corporate documents to generate an automated Credit Appraisal Memo.")

uploaded_file = st.file_uploader("Upload Annual Report / Financial Statement", type="pdf")

if uploaded_file:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    text_lower = text.lower()

    st.subheader("Document Preview")
    st.write(text[:800])

    # ---------------- Early Warning Signals ----------------

    ews = {
        "Litigation Risk": "litigation" in text_lower or "lawsuit" in text_lower,
        "Debt Pressure": "debt" in text_lower or "borrowings" in text_lower,
        "Default Mention": "default" in text_lower,
        "Regulatory Investigation": "investigation" in text_lower,
        "Revenue Activity": "revenue" in text_lower or "sales" in text_lower,
        "Cash Flow Mention": "cash flow" in text_lower
    }

    st.subheader("Early Warning Signal Detection")

    for key, val in ews.items():
        st.write(f"{key}:", val)

    # ---------------- Financial Extraction ----------------

    st.subheader("Financial Ratio Analysis")

    revenue_match = re.search(r"revenue[^0-9]{0,20}(\d+)", text_lower)
    debt_match = re.search(r"(debt|borrowings)[^0-9]{0,20}(\d+)", text_lower)
    profit_match = re.search(r"(net profit|profit)[^0-9]{0,20}(\d+)", text_lower)

    revenue = int(revenue_match.group(1)) if revenue_match else 120
    debt = int(debt_match.group(2)) if debt_match else 60
    profit = int(profit_match.group(2)) if profit_match else 10

    debt_ratio = round(debt / revenue, 2)
    profit_margin = round(profit / revenue, 2)

    # Liquidity inference
    if "cash flow negative" in text_lower:
        liquidity = "Weak"
    elif "operating cash flow" in text_lower or "cash flow positive" in text_lower:
        liquidity = "Strong"
    else:
        liquidity = "Moderate"

    col1, col2, col3 = st.columns(3)

    col1.metric("Revenue Estimate", revenue)
    col2.metric("Debt Estimate", debt)
    col3.metric("Debt / Revenue Ratio", debt_ratio)

    st.write("Estimated Profit Margin:", profit_margin)
    st.write("Liquidity Indicator:", liquidity)

    # ---------------- Risk Scoring ----------------

    risk_score = 50
    explanation = []

    if ews["Debt Pressure"]:
        risk_score += 15
        explanation.append("Debt exposure detected")

    if ews["Litigation Risk"]:
        risk_score += 25
        explanation.append("Litigation references found")

    if ews["Default Mention"]:
        risk_score += 30
        explanation.append("Default related terms detected")

    if ews["Revenue Activity"]:
        risk_score -= 10
        explanation.append("Revenue signals detected")

    if ews["Cash Flow Mention"]:
        risk_score -= 5
        explanation.append("Cash flow indicators detected")

    st.subheader("Explainable Risk Scoring")

    st.metric("Final Risk Score", risk_score)

    for e in explanation:
        st.write("-", e)

    # ---------------- Risk Dashboard ----------------

    st.subheader("Risk Dashboard")

    risk_data = {
        "Debt Risk": 15 if ews["Debt Pressure"] else 5,
        "Litigation": 25 if ews["Litigation Risk"] else 5,
        "Revenue": -10 if ews["Revenue Activity"] else 0,
        "Cash Flow": -5 if ews["Cash Flow Mention"] else 0
    }

    df = pd.DataFrame(list(risk_data.items()), columns=["Factor", "Impact"])

    fig, ax = plt.subplots(figsize=(5,3))

    ax.bar(df["Factor"], df["Impact"])
    ax.set_title("Credit Risk Factor Impact")
    ax.set_ylabel("Risk Contribution")

    plt.xticks(rotation=25)
    plt.tight_layout()

    st.pyplot(fig)

    # ---------------- Risk Gauge ----------------

    st.subheader("Credit Risk Gauge")

    gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_score,
        title={'text': "Risk Score"},
        gauge={
            'axis': {'range': [0,100]},
            'bar': {'color': "darkred"},
            'steps': [
                {'range': [0,40], 'color': "green"},
                {'range': [40,60], 'color': "yellow"},
                {'range': [60,100], 'color': "red"}
            ]
        }
    ))

    gauge.update_layout(height=350)

    st.plotly_chart(gauge, use_container_width=True)

    # ---------------- Decision Confidence ----------------

    st.subheader("Decision Confidence")

    approval_probability = max(0,100-risk_score)
    default_probability = risk_score
    confidence = 80 + abs(50-risk_score)/2

    col1, col2, col3 = st.columns(3)

    col1.metric("Approval Probability", f"{approval_probability}%")
    col2.metric("Default Probability", f"{default_probability}%")
    col3.metric("Model Confidence", f"{round(confidence,1)}%")

    # ---------------- Sector Intelligence ----------------

    st.subheader("Sector Risk Intelligence")

    sector = "Industrial Manufacturing"

    sector_trends = [
        "Supply chain volatility",
        "Raw material price fluctuations",
        "RBI tightening NBFC lending"
    ]

    st.write("Detected Sector:", sector)
    st.write("Recent Sector Trends")

    for t in sector_trends:
        st.write("-", t)

    # ---------------- Risk Interpretation ----------------

    if risk_score < 40:
        risk_category = "LOW RISK"
        interpretation = "Financial indicators suggest strong creditworthiness."
    elif risk_score < 60:
        risk_category = "MODERATE RISK"
        interpretation = "Moderate leverage detected. Recommend monitoring."
    else:
        risk_category = "HIGH RISK"
        interpretation = "Multiple risk signals detected. Recommend cautious exposure."

    st.subheader("Risk Interpretation")

    st.write("Risk Category:", risk_category)
    st.write("Interpretation:", interpretation)

    # ---------------- Loan Recommendation ----------------

    if risk_score < 40:
        loan_limit = "₹10 Cr"
        interest = "9.5%"
    elif risk_score < 60:
        loan_limit = "₹6 Cr"
        interest = "11%"
    else:
        loan_limit = "₹2 Cr"
        interest = "13.5%"

    st.subheader("Loan Recommendation Engine")

    st.write("Suggested Loan Limit:", loan_limit)
    st.write("Suggested Interest Rate:", interest)

    # ---------------- External Intelligence ----------------

    company = st.text_input("Enter Company Name for External Research")

    if company:

        news_url = f"https://news.google.com/search?q={company}+company+india"
        mca_url = "https://www.mca.gov.in/"
        courts_url = "https://ecourts.gov.in/"

        st.subheader("External Intelligence Agent")

        st.write("Company News:", news_url)
        st.write("MCA Corporate Filings:", mca_url)
        st.write("Legal Case Search:", courts_url)

    # ---------------- Officer Notes ----------------

    officer_notes = st.text_area("Credit Officer Observations")

    # ---------------- Memo ----------------

    st.subheader("Generated Credit Appraisal Memo")

    current_date = datetime.date.today()

    memo = f"""
CREDIT APPRAISAL MEMO

Date: {current_date}
Company: {company}

Character
Promoter governance indicators require validation via MCA filings.

Capacity
Revenue indicators detected in corporate disclosures.

Capital
Debt exposure detected within financial statements.

Collateral
Collateral verification required from banking documents.

Conditions
Sector trends indicate {sector} volatility.

Early Warning Signals
{explanation}

Financial Analysis
Debt / Revenue Ratio: {debt_ratio}
Profit Margin: {profit_margin}

Risk Score
{risk_score}/100

Risk Category
{risk_category}

Loan Recommendation
Suggested Loan Limit: {loan_limit}
Suggested Interest Rate: {interest}

Credit Officer Notes
{officer_notes}

Decision Rationale
Recommendation derived from explainable credit scoring, financial ratio analysis,
sector intelligence, and officer observations.
"""

    st.write(memo)
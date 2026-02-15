import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from services.company_service import get_company_profile
import json

# Custom background color and style
st.markdown(
    '''
    <style>
    body {
        background-color: #f0f4f8;
    }
    .stButton>button {
        background-color: #4F8EF7;
        color: white;
        border-radius: 8px;
        padding: 8px 16px;
        font-size: 16px;
    }
    .stTextInput>div>input {
        background-color: #eaf1fb;
        border-radius: 8px;
    }
    .stTable {
        background-color: #fff;
        border-radius: 8px;
    }
    </style>
    ''', unsafe_allow_html=True)

st.set_page_config(page_title="Company Summerizer", layout="wide")

st.title("Company Summerizer")


company_input = st.text_input(
    "Enter Company Name or Website",
    placeholder="Example: Tesla or tesla.com"
)


# Analyze Company button only
search_clicked = st.button("Analyze Company")








company_data = None
if search_clicked:
    if company_input:
        with st.spinner("Researching company..."):
            result = get_company_profile(company_input)
        try:
            if isinstance(result, dict) and list(result.keys()) == ["raw"]:
                st.error("Could not parse company data. Displaying raw LLM output below.")
                st.code(result["raw"])
            else:
                if isinstance(result, dict):
                    company_data = result
                else:
                    company_data = json.loads(result)
        except Exception as e:
            st.error("Could not parse company data. Please try again or check your input.")
            st.markdown("#### Debug Output")
            st.code(result)

# Display company summary if available
if company_data:
    st.subheader(company_data.get("company_name", "N/A"))
    st.markdown("---")
    st.markdown("### Summary")
    st.write(company_data.get("summary", "N/A"))
    st.markdown("---")
    st.markdown("### Ownership & Ticker")
    st.write("Public/Private:", company_data.get("public_or_private", "N/A"))
    ticker = company_data.get("ticker")
    if ticker is not None:
        if isinstance(ticker, dict):
            st.markdown("#### Ticker(s)")
            st.table([{"Symbol": k, "Type": v} for k, v in ticker.items()])
        elif isinstance(ticker, list):
            if all(isinstance(t, dict) for t in ticker):
                st.markdown("#### Ticker(s)")
                st.table(ticker)
            elif all(isinstance(t, str) for t in ticker):
                st.write("Ticker(s):", ", ".join(ticker))
            else:
                st.write("Ticker(s):", ticker)
        else:
            st.write("Ticker(s):", ticker)
    else:
        st.write("Ticker(s): N/A")
    st.markdown("---")
    st.markdown("### Market Cap")
    market_cap = company_data.get("market_cap")
    if market_cap is not None:
        if isinstance(market_cap, dict):
            for k, v in market_cap.items():
                st.write(f"{k}: {v}")
        elif isinstance(market_cap, str):
            st.write("Market Cap:", market_cap)
        else:
            st.write("Market Cap:", market_cap)
    else:
        st.write("Market Cap: N/A")
    st.markdown("---")
    st.markdown("### Financials")
    revenue = company_data.get("revenue")
    if revenue is not None:
        if isinstance(revenue, dict):
            st.table([{k: v} for k, v in revenue.items()])
        elif isinstance(revenue, str):
            st.write("Revenue:", revenue)
        else:
            st.write("Revenue:", revenue)
    else:
        st.write("Revenue: N/A")
    ebitda = company_data.get("ebitda")
    st.write("EBITDA:", ebitda if ebitda is not None else "N/A")
    st.markdown("---")
    st.markdown("### Executives")
    executives = company_data.get("executives")
    if executives is not None:
        if isinstance(executives, list) and all(isinstance(ex, dict) for ex in executives):
            st.table([{"Name": ex.get("name", "N/A"), "Title": ex.get("title", "N/A")} for ex in executives])
        else:
            st.write(executives)
    else:
        st.write("No executive data available.")
    st.markdown("---")
    st.markdown("### Parent Company")
    st.write(company_data.get("parent_company", "N/A"))
    st.markdown("---")
    st.markdown("### Subsidiaries")
    subsidiaries = company_data.get("subsidiaries")
    if subsidiaries is not None:
        if isinstance(subsidiaries, dict):
            for key, value in subsidiaries.items():
                st.markdown(f"#### {key.replace('_', ' ').title()}" )
                if isinstance(value, list):
                    if value and all(isinstance(item, dict) for item in value):
                        st.table(value)
                    else:
                        st.table({"Subsidiary": value})
                elif isinstance(value, dict):
                    st.write(value)
                else:
                    st.write(value)
        elif isinstance(subsidiaries, list):
            if subsidiaries and all(isinstance(item, dict) for item in subsidiaries):
                st.table(subsidiaries)
            else:
                st.table({"Subsidiary": subsidiaries})
        else:
            st.write(subsidiaries)
    else:
        st.write("No subsidiaries data available.")
    st.markdown("---")
    st.markdown("### Recent Announcements")
    recent_announcements = company_data.get("recent_announcements")
    if recent_announcements is not None:
        if isinstance(recent_announcements, list):
            if all(isinstance(ann, dict) for ann in recent_announcements):
                st.table([ann for ann in recent_announcements])
            elif all(isinstance(ann, str) for ann in recent_announcements):
                st.table({"Announcement": recent_announcements})
            else:
                st.write(recent_announcements)
        else:
            st.write(recent_announcements)
    else:
        st.write("No recent announcements available.")




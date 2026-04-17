import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="InvestWise AI", page_icon="💰", layout="wide")

# UI style
st.markdown("""
<style>
.title {font-size:40px; font-weight:700;}
.sub {color:gray; margin-bottom:20px;}
.card {padding:15px; border-radius:12px; background:#111827; color:white;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">InvestWise AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Smart beginner investment simulator</div>', unsafe_allow_html=True)

menu = st.sidebar.radio("Menu", [
    "Home",
    "Risk Profiling",
    "Portfolio",
    "Goal Planner",
    "SIP Calculator",
    "Inflation",
    "Market Insights",
    "AI Chatbot",
    "Learning",
    "Dashboard"
])

# HOME
if menu == "Home":
    c1, c2, c3 = st.columns(3)
    c1.metric("Users", "12K+")
    c2.metric("Avg Return", "11.5%")
    c3.metric("Models", "3")

    st.write("All-in-one investment learning and planning tool for beginners.")

# RISK
elif menu == "Risk Profiling":
    q1 = st.radio("Market falls 20%:", ["Sell", "Wait", "Buy More"])
    q2 = st.radio("Experience:", ["Beginner", "Intermediate", "Advanced"])
    q3 = st.radio("Time:", ["1 Year", "3 Years", "5+ Years"])

    score = 0
    for i in [q1, q2, q3]:
        if i in ["Sell", "Beginner", "1 Year"]:
            score += 1
        elif i in ["Wait", "Intermediate", "3 Years"]:
            score += 2
        else:
            score += 3

    risk = "Conservative" if score <= 4 else "Balanced" if score <= 7 else "Aggressive"
    st.success("Risk Type: " + risk)

# PORTFOLIO
elif menu == "Portfolio":
    risk = st.selectbox("Risk Level", ["Conservative", "Balanced", "Aggressive"])

    if risk == "Conservative":
        values = [60, 30, 10]
    elif risk == "Balanced":
        values = [40, 40, 20]
    else:
        values = [25, 40, 35]

    labels = ["Debt", "Large Cap", "Mid/Small Cap"]

    fig = go.Figure(data=[go.Pie(labels=labels, values=values)])
    st.plotly_chart(fig, use_container_width=True)

# GOAL
elif menu == "Goal Planner":
    income = st.number_input("Monthly Income", 10000, 300000, 30000)
    goal = st.selectbox("Goal", ["Bike", "House", "Education", "Emergency", "Retirement"])

    targets = {
        "Bike": 120000,
        "House": 1500000,
        "Education": 500000,
        "Emergency": income * 6,
        "Retirement": 10000000
    }

    years = {
        "Bike": 2,
        "House": 10,
        "Education": 5,
        "Emergency": 2,
        "Retirement": 25
    }

    monthly = targets[goal] / (years[goal] * 12)
    st.metric("Monthly Investment Needed", f"₹ {int(monthly):,}")

# SIP
elif menu == "SIP Calculator":
    sip = st.slider("Monthly SIP", 1000, 50000, 5000)
    years = st.slider("Years", 1, 30, 10)

    rate = 0.12
    months = years * 12

    value = 0
    curve = []

    for _ in range(months):
        value = value * (1 + rate/12) + sip
        curve.append(value)

    st.metric("Final Value", f"₹ {int(value):,}")

    fig = go.Figure()
    fig.add_trace(go.Scatter(y=curve))
    st.plotly_chart(fig, use_container_width=True)

# INFLATION
elif menu == "Inflation":
    amt = st.number_input("Today Value", 1000, 10000000, 100000)
    rate = st.slider("Inflation %", 1, 15, 6)
    years = st.slider("Years", 1, 30, 10)

    future = amt * ((1 + rate/100) ** years)
    st.metric("Future Cost", f"₹ {int(future):,}")

# MARKET
elif menu == "Market Insights":
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Sensex", "+0.8%")
    c2.metric("Nifty", "+0.7%")
    c3.metric("Gold", "+1.2%")
    c4.metric("FD", "6.5%")

# CHATBOT
elif menu == "AI Chatbot":
    q = st.text_input("Ask anything")

    if q:
        q = q.lower()

        if "1000" in q:
            st.success("Start SIP with index funds.")
        elif "safe" in q or "fd" in q:
            st.success("FD, PPF are safer options.")
        elif "stock" in q:
            st.success("Start small and diversify.")
        elif "emergency" in q:
            st.success("Keep 3-6 months expenses saved.")
        else:
            st.success("Invest consistently for long term.")

# LEARNING
elif menu == "Learning":
    topic = st.selectbox("Topic", ["SIP", "Mutual Fund", "Risk", "Diversification"])

    info = {
        "SIP": "Monthly fixed investing method.",
        "Mutual Fund": "Professionally managed money pool.",
        "Risk": "Uncertainty in returns.",
        "Diversification": "Spreading investments."
    }

    st.info(info[topic])

# DASHBOARD
elif menu == "Dashboard":
    c1, c2, c3 = st.columns(3)
    c1.metric("Savings Score", "78/100")
    c2.metric("Risk", "Balanced")
    c3.metric("Progress", "42%")

    fig = go.Figure()
    fig.add_trace(go.Bar(x=["Equity", "Debt", "Cash"], y=[40, 35, 25]))
    st.plotly_chart(fig, use_container_width=True)
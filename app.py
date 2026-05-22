import streamlit as st
import pandas as pd
import plotly.express as px
import requests
import numpy as np
import time
from datetime import datetime

session = requests.Session()

try:
    from sklearn.ensemble import RandomForestClassifier
except ImportError:
    RandomForestClassifier = None

st.set_page_config(
    page_title="AI Crypto Portfolio Assistant",
    page_icon="📊",
    layout="wide",
)

st.markdown(
    """
    <style>
    :root {
        color-scheme: dark;
        font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    .stApp {
        background: radial-gradient(circle at top left, rgba(56, 189, 248, 0.14), transparent 18%),
                    radial-gradient(circle at bottom right, rgba(168, 85, 247, 0.10), transparent 18%),
                    #030712;
        color: #e2e8f0;
    }
    .stApp * {
        color: #e2e8f0 !important;
    }
    .css-1d391kg, .stSidebar, .css-1emrehy, .css-1y4p8pa, .css-1kyxreq {
        background: rgba(8, 15, 31, 0.96) !important;
        border: 1px solid rgba(148, 163, 184, 0.24) !important;
        box-shadow: 0 28px 80px rgba(0, 0, 0, 0.30) !important;
        border-radius: 24px !important;
    }
    .stSidebar .css-1d391kg {
        background: rgba(8, 15, 31, 0.96) !important;
    }
    label, .stTextInput, .stNumberInput, .stSelectbox, .stMultiselect, .stSlider {
        color: #e2e8f0 !important;
    }
    input, textarea, select, .stSlider, .stButton button {
        color: #f8fafc !important;
        background: rgba(10, 18, 34, 0.94) !important;
        border: 1px solid rgba(148, 163, 184, 0.20) !important;
    }
    .st-bb, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown p {
        color: #f8fafc !important;
    }
    .stMarkdown h1 {
        font-size: 2.75rem;
        font-weight: 800;
    }
    .stMarkdown h2 {
        font-size: 1.5rem;
        font-weight: 700;
    }
    .stMarkdown p {
        color: #cbd5e1 !important;
    }
    div[data-testid="metric-container"] {
        background: rgba(15, 23, 42, 0.94) !important;
        border: 1px solid rgba(148, 163, 184, 0.22) !important;
        border-radius: 18px !important;
        padding: 18px !important;
    }
    .card {
        background: rgba(15, 23, 42, 0.97);
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-radius: 24px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 24px 80px rgba(0, 0, 0, 0.35);
    }
    .outline-card {
        background: rgba(8, 15, 31, 0.98);
        border: 1px solid rgba(56, 189, 248, 0.24);
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 24px;
    }
    .section-title {
        color: #ffffff !important;
        font-size: 1.35rem;
        font-weight: 700;
        margin-bottom: 10px;
    }
    .section-subtitle {
        color: #cbd5e1 !important;
        margin-bottom: 18px;
    }
    .badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 6px 14px;
        border-radius: 999px;
        background: rgba(56, 189, 248, 0.18);
        color: #dbeafe;
        font-size: 0.85rem;
        font-weight: 700;
        margin-bottom: 12px;
    }
    .positive {
        color: #4ade80 !important;
    }
    .negative {
        color: #f87171 !important;
    }
    .neutral {
        color: #93c5fd !important;
    }
    ul, ol, li {
        list-style: none !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    div[role="listbox"] li, div[role="menu"] li {
        list-style: none !important;
    }
    .stMultiSelect, .stSelectbox, .stTextInput, .stNumberInput {
        color: #e2e8f0 !important;
        background: rgba(10, 18, 34, 0.96) !important;
        border: 1px solid rgba(148, 163, 184, 0.25) !important;
    }
    .stMultiSelect span[data-baseweb="tag"] {
        background: rgba(15, 23, 42, 0.90) !important;
        border: 1px solid rgba(56, 189, 248, 0.45) !important;
        border-radius: 14px !important;
        color: #f8fafc !important;
        display: inline-flex !important;
        padding: 6px 12px !important;
        margin: 4px 4px 4px 0 !important;
        font-weight: 600 !important;
        box-shadow: inset 0 0 0 1px rgba(255,255,255,0.04);
    }
    .stMultiSelect span[data-baseweb="tag"]::before {
        display: none !important;
    }
    .stMultiSelect span[data-baseweb="tag"] span {
        color: #f8fafc !important;
    }
    .stMultiSelect span[data-baseweb="tag"] svg {
        fill: #cbd5e1 !important;
    }
    div[data-baseweb="select"] * {
        color: #e2e8f0 !important;
        background: rgba(10, 18, 34, 0.96) !important;
    }
    div[data-baseweb="select"] div[role="button"], div[data-baseweb="select"] div[role="combobox"], div[data-baseweb="select"] div[role="search"], div[data-baseweb="select"] input {
        color: #e2e8f0 !important;
        background: rgba(10, 18, 34, 0.96) !important;
        border: 1px solid rgba(148, 163, 184, 0.25) !important;
    }
    div[data-baseweb="select"] div[role="combobox"] * {
        color: #e2e8f0 !important;
        background: rgba(10, 18, 34, 0.96) !important;
    }
    div[data-baseweb="select"] input::placeholder,
    div[data-baseweb="select"] input::-webkit-input-placeholder,
    div[data-baseweb="select"] input:-ms-input-placeholder,
    div[data-baseweb="select"] input::-ms-input-placeholder {
        color: #cbd5e1 !important;
        opacity: 1 !important;
    }
    div[data-baseweb="select"] div[role="option"], div[data-baseweb="select"] div[role="option"] span {
        color: #e2e8f0 !important;
        background: rgba(15, 23, 42, 0.96) !important;
    }
    div[data-baseweb="select"] div[role="option"] svg {
        fill: #e2e8f0 !important;
    }
    div[data-baseweb="select"] div[role="option"]:hover, div[data-baseweb="select"] div[role="option"][aria-selected="true"] {
        background: rgba(56, 189, 248, 0.18) !important;
    }
    div[role="listbox"] > div, div[role="menu"] > div {
        background: rgba(15, 23, 42, 0.95) !important;
        color: #e2e8f0 !important;
    }
    div[role="listbox"] div[role="option"], div[role="menu"] div[role="option"] {
        background: rgba(15, 23, 42, 0.95) !important;
        color: #e2e8f0 !important;
    }
    div[role="listbox"] div[role="option"]:hover, div[role="menu"] div[role="option"]:hover {
        background: rgba(56, 189, 248, 0.16) !important;
    }
    div[role="listbox"] div[role="option"][aria-selected="true"], div[role="menu"] div[role="option"][aria-selected="true"] {
        background: rgba(56, 189, 248, 0.22) !important;
        border-left: 3px solid #38bdf8 !important;
    }
    .stDataFrame {
        border-radius: 20px;
        overflow: hidden;
    }
    .stDataFrame td, .stDataFrame th {
        color: #f8fafc !important;
        background: rgba(10, 18, 34, 0.85) !important;
    }
    .css-17l1gb6 {
        color: #f8fafc !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

available_coins = [
    "bitcoin",
    "ethereum",
    "tether",
    "usd-coin",
    "binancecoin",
    "ripple",
    "solana",
    "cardano",
    "polygon",
    "dogecoin",
    "avalanche-2",
    "shiba-inu",
    "chainlink",
    "tron",
    "toncoin",
    "litecoin",
    "internet-computer",
    "dai",
    "near",
    "sui",
    "uniswap",
    "bitcoin-cash",
    "stellar",
    "filecoin",
    "fantom",
]

coin_labels = {
    "bitcoin": "Bitcoin (BTC)",
    "ethereum": "Ethereum (ETH)",
    "tether": "Tether (USDT)",
    "usd-coin": "USD Coin (USDC)",
    "binancecoin": "BNB (BNB)",
    "ripple": "Ripple (XRP)",
    "solana": "Solana (SOL)",
    "cardano": "Cardano (ADA)",
    "polygon": "Polygon (MATIC)",
    "dogecoin": "Dogecoin (DOGE)",
    "avalanche-2": "Avalanche (AVAX)",
    "shiba-inu": "Shiba Inu (SHIB)",
    "chainlink": "Chainlink (LINK)",
    "tron": "TRON (TRX)",
    "toncoin": "TON (TON)",
    "litecoin": "Litecoin (LTC)",
    "internet-computer": "Internet Computer (ICP)",
    "dai": "Dai (DAI)",
    "near": "NEAR Protocol (NEAR)",
    "sui": "Sui (SUI)",
    "uniswap": "Uniswap (UNI)",
    "bitcoin-cash": "Bitcoin Cash (BCH)",
    "stellar": "Stellar (XLM)",
    "filecoin": "Filecoin (FIL)",
    "fantom": "Fantom (FTM)",
}

risk_scores = {
    "bitcoin": 2,
    "ethereum": 3,
    "tether": 1,
    "usd-coin": 1,
    "binancecoin": 4,
    "ripple": 5,
    "solana": 6,
    "cardano": 5,
    "polygon": 5,
    "dogecoin": 8,
    "avalanche-2": 6,
    "shiba-inu": 9,
    "chainlink": 5,
    "tron": 7,
    "toncoin": 6,
    "litecoin": 5,
    "internet-computer": 7,
    "dai": 1,
    "near": 6,
    "sui": 7,
    "uniswap": 5,
    "bitcoin-cash": 6,
    "stellar": 5,
    "filecoin": 6,
    "fantom": 6,
}

last_market_data = {}

@st.cache_data(ttl=300)
def fetch_market_data(ids_tuple):
    global last_market_data
    if not ids_tuple:
        return {}

    max_chunk_size = 10
    combined_result = {}
    for start in range(0, len(ids_tuple), max_chunk_size):
        chunk_ids = ids_tuple[start : start + max_chunk_size]
        chunk_string = ",".join(chunk_ids)
        url = (
            "https://api.coingecko.com/api/v3/simple/price?"
            f"ids={chunk_string}&vs_currencies=usd&include_24hr_change=true"
        )
        retries = 3
        backoff = 1
        for attempt in range(1, retries + 1):
            try:
                response = session.get(url, timeout=10)
                response.raise_for_status()
                raw = response.json()
                for coin in chunk_ids:
                    combined_result[coin] = {
                        "price": raw.get(coin, {}).get("usd", 0.0),
                        "change": raw.get(coin, {}).get("usd_24h_change", 0.0),
                    }
                break
            except requests.exceptions.HTTPError as exc:
                status_code = exc.response.status_code if exc.response is not None else None
                if status_code == 429 or status_code in {500, 502, 503, 504}:
                    if attempt < retries:
                        time.sleep(backoff)
                        backoff *= 2
                        continue
                    st.warning(
                        "CoinGecko rate limit reached. Showing the last cached ticker values where possible."
                    )
                else:
                    st.error(f"Error fetching market data: {exc}")
                    break
            except requests.exceptions.RequestException:
                if attempt < retries:
                    time.sleep(backoff)
                    backoff *= 2
                    continue
                st.warning("Market data request failed. Using cached values if available.")
                break
            except Exception as exc:
                st.error(f"Unexpected error fetching market data: {exc}")
                break
        if start + max_chunk_size < len(ids_tuple):
            time.sleep(0.7)

    if combined_result:
        last_market_data = combined_result
        return combined_result

    return {
        coin: last_market_data.get(coin, {"price": 0.0, "change": 0.0})
        for coin in ids_tuple
    }

@st.cache_data(ttl=86400)
def get_logo_bytes(url: str):
    try:
        response = requests.get(url, timeout=8)
        response.raise_for_status()
        return response.content
    except Exception:
        return None


def calculate_portfolio_risk(df: pd.DataFrame) -> float:
    if df.empty:
        return 0.0

    normalized_total = df["normalized_pct"].sum()
    weighted_score = np.average(df["risk"], weights=df["normalized_pct"]) if normalized_total > 0 else df["risk"].mean()

    blue_chip_pct = df[df["coin"].isin(["bitcoin", "ethereum"])]["normalized_pct"].sum()
    stable_pct = df[df["coin"].isin(["tether", "usd-coin", "dai"])]["normalized_pct"].sum()
    high_risk_pct = df[df["coin"].isin(["dogecoin", "shiba-inu"])]["normalized_pct"].sum()
    mid_cap_pct = df[df["coin"].isin(["binancecoin", "solana", "cardano", "chainlink", "polygon"])]["normalized_pct"].sum()
    meme_pct = df[df["coin"].isin(["dogecoin", "shiba-inu"])]["normalized_pct"].sum()

    adjusted_score = (
        weighted_score * 0.7
        + high_risk_pct * 0.1
        + meme_pct * 0.1
        + mid_cap_pct * 0.05
        - blue_chip_pct * 0.1
        - stable_pct * 0.08
    )

    return round(max(0.0, min(10.0, adjusted_score)), 2)

st.title("📊 AI Crypto Portfolio Assistant")
st.markdown("A premium AI-powered crypto dashboard for allocation, risk, and market insight.")

with st.sidebar:
    st.header("Portfolio Builder")
    st.markdown("Adjust your positions and build a custom token universe from the default top 25.")
    portfolio_budget = st.number_input(
        "Portfolio size (USD)",
        min_value=1,
        value=10000,
        step=1,
        format="%d",
        help="Enter the total dollar amount for your portfolio.",
    )
    selected_coins = st.multiselect(
        "Choose tokens",
        options=available_coins,
        default=available_coins[:8],
        format_func=lambda coin: coin_labels[coin],
        help="Add or remove tokens from the default selection.",
        key="selected_coins",
    )
    selected_count = len(selected_coins)
    if selected_count > 0:
        current_max = st.session_state.get("max_tokens", 8)
        if current_max > selected_count:
            st.session_state["max_tokens"] = selected_count
        elif "max_tokens" not in st.session_state:
            st.session_state["max_tokens"] = min(8, selected_count)

    max_tokens = st.slider(
        "Max tokens to include",
        min_value=1,
        max_value=len(available_coins),
        value=st.session_state.get("max_tokens", 8),
        help="Set how many tokens you want to include in the portfolio.",
        key="max_tokens",
    )

    if selected_count > max_tokens:
        st.warning(
            f"You selected {selected_count} tokens, but the max is {max_tokens}. The portfolio will use the first {max_tokens} tokens in your selection."
        )
        selected_coins = selected_coins[:max_tokens]

    st.markdown("---")
    st.markdown("**Personalize your portfolio:** only tokens selected above will appear in the dashboard.")

    allocations = {}
    if selected_coins:
        base_share = 100 // len(selected_coins)
        share_values = [base_share] * len(selected_coins)
        remainder = 100 - sum(share_values)
        for i in range(remainder):
            share_values[i] += 1

        for coin, share in zip(selected_coins, share_values):
            allocations[coin] = st.slider(
                coin_labels[coin],
                min_value=0,
                max_value=100,
                value=share,
                step=1,
            )
    else:
        st.info("Select at least one token to configure allocation sliders.")
        for coin in available_coins[:max_tokens]:
            allocations[coin] = 0

    st.markdown("---")
    st.markdown("**Pro Tip:** Keep BTC + ETH above 55% for stability. Reduce meme exposure to minimize risk.")

selected_coins = [coin for coin, value in allocations.items() if value > 0]
market_data = fetch_market_data(tuple(selected_coins))

if not selected_coins:
    st.warning("Please allocate at least one asset in the sidebar to populate the dashboard.")
else:
    rows = []
    total_pct = sum(allocations.values())
    normalized_allocations = {
        coin: (alloc / total_pct * 100 if total_pct > 0 else 0)
        for coin, alloc in allocations.items()
    }

    for coin in selected_coins:
        allocation_pct = allocations[coin]
        normalized_pct = normalized_allocations[coin]
        price = market_data.get(coin, {}).get("price", 0.0)
        change = market_data.get(coin, {}).get("change", 0.0)
        allocation_value = round(portfolio_budget * normalized_pct / 100, 2)
        quantity = round(allocation_value / price, 6) if price else 0
        market_value = round(quantity * price, 2)

        rows.append(
            {
                "coin": coin,
                "asset": coin_labels[coin],
                "allocation_pct": allocation_pct,
                "normalized_pct": round(normalized_pct, 2),
                "allocation_value": allocation_value,
                "price": price,
                "change": change,
                "quantity": quantity,
                "market_value": market_value,
                "risk": risk_scores.get(coin, 5),
            }
        )

    df = pd.DataFrame(rows)
    total_value = df["market_value"].sum()
    total_allocation_value = df["allocation_value"].sum()
    avg_change = round(df["change"].mean(), 2)
    portfolio_risk_score = calculate_portfolio_risk(df)
    diversification = round(10 - df["normalized_pct"].max() / 10, 1)
    portfolio_sentiment = "Bullish"
    if avg_change < -0.5:
        portfolio_sentiment = "Bearish"
    elif avg_change < 0.5:
        portfolio_sentiment = "Neutral"

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Portfolio Budget", f"${portfolio_budget:,.0f}")
    c2.metric("Estimated Value", f"${total_value:,.0f}")
    c3.metric("AI Risk Level", "High" if portfolio_risk_score >= 6 else "Medium" if portfolio_risk_score >= 4 else "Low", f"{portfolio_risk_score}/10")
    c4.metric("Market Sentiment", portfolio_sentiment, f"{avg_change}%")

    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'>Premium Portfolio Overview</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-subtitle'>A premium fintech view of your crypto allocation and performance.</div>", unsafe_allow_html=True)
        allocation_fig = px.pie(
            df,
            names="asset",
            values="normalized_pct",
            hole=0.45,
            color_discrete_sequence=[
                "#38bdf8",
                "#818cf8",
                "#8b5cf6",
                "#22c55e",
                "#f97316",
                "#fb7185",
                "#facc15",
                "#2dd4bf",
            ],
        )
        allocation_fig.update_layout(showlegend=False, margin=dict(l=0, r=0, t=40, b=0), paper_bgcolor="rgba(0,0,0,0)")
        allocation_fig.update_traces(textinfo="percent+label")
        st.plotly_chart(allocation_fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    risk_df = df.sort_values("risk", ascending=False)
    risk_fig = px.bar(
        risk_df,
        x="asset",
        y="risk",
        color="risk",
        labels={"asset": "Asset", "risk": "Risk Score"},
        color_continuous_scale=["#f97316", "#f59e0b", "#10b981"],
    )
    risk_fig.update_layout(margin=dict(l=0, r=0, t=40, b=0), showlegend=False, paper_bgcolor="rgba(0,0,0,0)")

    trend_df = pd.DataFrame({
        "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "value": np.round(np.linspace(total_value * 0.94, total_value * 1.06, 7), 2),
    })
    trend_fig = px.line(
        trend_df,
        x="day",
        y="value",
        title="Portfolio Performance Trend",
        markers=True,
        template="plotly_dark",
    )
    trend_fig.update_layout(margin=dict(l=0, r=0, t=40, b=0), paper_bgcolor="rgba(0,0,0,0)")

    chart_col1, chart_col2 = st.columns([2, 1])
    with chart_col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'>Performance Trend</div>", unsafe_allow_html=True)
        st.plotly_chart(trend_fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with chart_col2:
        st.markdown("<div class='outline-card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'>AI Insight</div>", unsafe_allow_html=True)

        def extract_features(portfolio: pd.DataFrame):
            high_risk = portfolio[portfolio["coin"].isin(["dogecoin", "shiba-inu"])]["normalized_pct"].sum()
            blue_chip = portfolio[portfolio["coin"].isin(["bitcoin", "ethereum"])]["normalized_pct"].sum()
            mid_cap = portfolio[portfolio["coin"].isin(["binancecoin", "solana", "cardano", "chainlink", "polygon"])]["normalized_pct"].sum()
            stable = portfolio[portfolio["coin"].isin(["tether", "usd-coin", "dai"])]["normalized_pct"].sum()
            meme = portfolio[portfolio["coin"].isin(["dogecoin", "shiba-inu"])]["normalized_pct"].sum()
            return [high_risk, blue_chip, mid_cap, stable, meme]

        features = extract_features(df)
        ai_text = "Low Risk"
        ai_style = "positive"
        risk_score = portfolio_risk_score

        if RandomForestClassifier is not None:
            model = RandomForestClassifier(n_estimators=120, random_state=42)
            X = [
                [5, 70, 20, 5, 5],
                [15, 60, 15, 10, 5],
                [25, 50, 15, 5, 10],
                [40, 35, 10, 5, 15],
                [50, 25, 5, 5, 15],
                [35, 30, 20, 5, 10],
                [10, 55, 25, 5, 5],
                [20, 45, 25, 5, 5],
                [5, 80, 10, 5, 0],
                [30, 40, 20, 5, 10],
                [60, 20, 5, 5, 20],
            ]
            y = [0, 0, 1, 1, 2, 1, 0, 1, 0, 1, 2]
            model.fit(X, y)
            prediction = model.predict([features])[0]
            if prediction == 1:
                ai_text = "Medium Risk"
                ai_style = "neutral"
                risk_score = max(risk_score, 4.5)
            elif prediction == 2:
                ai_text = "High Risk"
                ai_style = "negative"
                risk_score = max(risk_score, 6.5)
            else:
                risk_score = min(risk_score, 4.0)
        else:
            high_risk, blue_chip, mid_cap, stable, meme = features
            rule_score = (high_risk * 1.1) + (meme * 1.3) - (blue_chip * 0.4) - (stable * 0.3) + (mid_cap * 0.2)
            risk_score = round(max(0.0, min(10.0, (risk_score + rule_score) / 2)), 2)
            if risk_score >= 6.5:
                ai_text = "High Risk"
                ai_style = "negative"
            elif risk_score >= 4.5:
                ai_text = "Medium Risk"
                ai_style = "neutral"
            else:
                ai_text = "Low Risk"
                ai_style = "positive"

        st.markdown(f"<div class='{ai_style}'>AI Risk Prediction: {ai_text}</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-subtitle'>Analyzing asset mix, volatility exposure, stable-coin buffer, and concentration risk.</div>", unsafe_allow_html=True)
        st.write("• High BTC/ETH exposure lowers systemic risk.")
        st.write("• Large meme or dogecoin exposure increases volatility risk.")
        st.write("• Stablecoin allocation helps mitigate drawdowns.")
        st.write("• Balance mid-cap positions for smoother risk-adjusted performance.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Holdings Overview</div>", unsafe_allow_html=True)
    table_df = df[["asset", "normalized_pct", "allocation_value", "price", "change", "market_value"]].copy()
    table_df.columns = ["Asset", "Allocation (%)", "Allocation Value (USD)", "Price (USD)", "24h Change (%)", "Market Value"]
    st.dataframe(table_df, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='outline-card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Premium Signals</div>", unsafe_allow_html=True)
    st.write("- Live CoinGecko pricing powers the portfolio value.")
    st.write("- AI risk model evaluates allocation concentration and volatility exposure.")
    st.write("- Use the sidebar to rapidly test different allocation scenarios.")
    st.markdown("</div>", unsafe_allow_html=True)

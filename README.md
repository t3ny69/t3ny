# AI Crypto Portfolio Assistant

A lightweight AI-powered crypto portfolio assistant built with Streamlit.

## Features

- Add crypto holdings
- Pie chart visualization
- Risk analysis
- Diversification score
- Market sentiment
- AI-style recommendations
- Dark crypto dashboard UI

## Setup

1. Install Python and add it to PATH.
2. Open this folder in VS Code.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Notes

- The app uses CoinGecko for live Bitcoin market sentiment.
- Portfolio risk is evaluated with a simple rule-based scoring system.
- Future features include wallet integration, on-chain analysis, and AI risk prediction.

## Hackathon Demo Flow

1. Open app
2. Add portfolio allocations in the sidebar
3. Show pie chart and allocation breakdown
4. Highlight risk score and diversification
5. Display market sentiment
6. Review AI recommendations

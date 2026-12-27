from alpaca.trading.client import TradingClient
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("ALPACA_API_KEY")
api_secret = os.getenv("ALPACA_API_SECRET")

if not api_key or not api_secret:
    raise SystemExit(
        "Missing ALPACA_API_KEY or ALPACA_API_SECRET. "
        "Set them in the local .env file or process environment."
    )

try:
    client = TradingClient(api_key, api_secret, paper=True)
    account = client.get_account()
    print("connected", account.status, account.equity)
except Exception as e:
    print("err", e)

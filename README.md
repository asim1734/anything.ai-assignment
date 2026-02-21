# Setup Instructions

1. **Clone the repository and enter the directory:**
    ```bash
    git clone <your-repo-link>
    cd trading_bot
    ```
2. **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3. **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```
4. **Environment Variables:**
   Create a `.env` file in the root directory and add your testnet keys:
    ```env
    BINANCE_TESTNET_API_KEY=your_api_key_here
    BINANCE_TESTNET_SECRET_KEY=your_secret_key_here
    ```

## How to Run Examples

### CLI Interface

Use the `--help` flag to see all available commands:

```bash
python cli.py --help
```

**Example Market Order:**

```bash
python cli.py market BTCUSDT BUY 0.05
```

**Example Limit Order:**

```bash
python cli.py limit BTCUSDT SELL 0.05 100000
```

**Example Stop-Limit Order:**

```bash
python cli.py stop-limit BTCUSDT SELL 0.05 98000 99000
```

### Web UI

To launch the Streamlit web dashboard:

```bash
streamlit run ui.py
```

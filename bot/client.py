import os
import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

class BinanceTestnetClient:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(BinanceTestnetClient, cls).__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        load_dotenv()
        api_key = os.getenv("BINANCE_TESTNET_API_KEY")
        api_secret = os.getenv("BINANCE_TESTNET_SECRET_KEY")

        if not api_key or not api_secret:
            raise ValueError("API keys not found. Please ensure BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_SECRET_KEY are in your .env file.")

        try:
            self.client = Client(api_key, api_secret, testnet=True)
            
            self.client.futures_ping()
            logger.info("Successfully connected to Binance Futures Testnet.")
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error during initialization: {e}")
            raise
        except Exception as e:
            logger.error(f"Network or unexpected error during client initialization: {e}")
            raise

    def get_client(self) -> Client:
        return self.client

def get_binance_client() -> Client:
    return BinanceTestnetClient().get_client()
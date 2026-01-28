"""
Binance Futures Testnet API Client
Handles all API interactions with Binance Futures Testnet
"""

import time
import hmac
import hashlib
from urllib.parse import urlencode
import requests
from config import API_KEY, API_SECRET, BASE_URL
from logger_config import setup_logger

logger = setup_logger()


class BinanceClient:
    """
    Client for interacting with Binance Futures Testnet API
    """
    
    def __init__(self):
        self.api_key = API_KEY
        self.api_secret = API_SECRET
        self.base_url = BASE_URL
        
        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY and API_SECRET must be set in config.py")
        
        logger.info("BinanceClient initialized")
    
    def _generate_signature(self, params):
        """
        Generate HMAC SHA256 signature for API request
        """
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _get_headers(self):
        """
        Get headers for API request
        """
        return {
            'X-MBX-APIKEY': self.api_key
        }
    
    def _send_request(self, method, endpoint, params=None, signed=False):
        """
        Send HTTP request to Binance API
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            params: Request parameters
            signed: Whether request needs signature
        
        Returns:
            Response JSON
        """
        url = f"{self.base_url}{endpoint}"
        
        if params is None:
            params = {}
        
        # Add timestamp for signed requests
        if signed:
            params['timestamp'] = int(time.time() * 1000)
            params['signature'] = self._generate_signature(params)
        
        headers = self._get_headers()
        
        logger.info(f"Sending {method} request to {endpoint}")
        logger.debug(f"Parameters: {params}")
        
        try:
            if method == 'GET':
                response = requests.get(url, params=params, headers=headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, params=params, headers=headers, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            # Log response
            logger.info(f"Response status: {response.status_code}")
            logger.debug(f"Response body: {response.text}")
            
            # Check for errors
            if response.status_code != 200:
                error_msg = f"API Error {response.status_code}: {response.text}"
                logger.error(error_msg)
                raise Exception(error_msg)
            
            return response.json()
            
        except requests.exceptions.Timeout:
            error_msg = "Request timeout - please check your internet connection"
            logger.error(error_msg)
            raise Exception(error_msg)
        
        except requests.exceptions.ConnectionError:
            error_msg = "Connection error - unable to reach Binance API"
            logger.error(error_msg)
            raise Exception(error_msg)
        
        except requests.exceptions.RequestException as e:
            error_msg = f"Request failed: {str(e)}"
            logger.error(error_msg)
            raise Exception(error_msg)
    
    def place_order(self, symbol, side, order_type, quantity, price=None):
        """
        Place an order on Binance Futures Testnet
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            order_type: 'MARKET' or 'LIMIT'
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
        
        Returns:
            Order response from API
        """
        endpoint = "/fapi/v1/order"
        
        # Build parameters
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity
        }
        
        # Add price for LIMIT orders
        if order_type.upper() == 'LIMIT':
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            params['price'] = price
            params['timeInForce'] = 'GTC'  # Good Till Cancel
        
        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}")
        
        # Send the order
        response = self._send_request('POST', endpoint, params, signed=True)
        
        logger.info(f"Order response received: {response}")
        return response
    
    def get_account_info(self):
        """
        Get account information (useful for testing API connection)
        """
        endpoint = "/fapi/v2/account"
        return self._send_request('GET', endpoint, signed=True)
    
    def test_connectivity(self):
        """
        Test API connectivity
        """
        endpoint = "/fapi/v1/ping"
        try:
            self._send_request('GET', endpoint)
            logger.info("API connectivity test successful")
            return True
        except Exception as e:
            logger.error(f"API connectivity test failed: {str(e)}")
            return False
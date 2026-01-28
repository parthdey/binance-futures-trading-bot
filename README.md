# Binance Futures Testnet Trading Bot

A simple Python CLI application for placing orders on Binance Futures Testnet (USDT-M).

## 📋 Features

- ✅ Place **MARKET** and **LIMIT** orders
- ✅ Support for both **BUY** and **SELL** sides
- ✅ Clean CLI interface with validation
- ✅ Structured logging to file
- ✅ Comprehensive error handling
- ✅ Clear, readable code structure

## 🏗️ Project Structure

```
trading-bot/
│
├── trading_bot.py       # Main CLI application
├── binance_client.py    # API client layer
├── logger_config.py     # Logging configuration
├── config.py            # API credentials (YOU MUST EDIT THIS)
├── requirements.txt     # Python dependencies
└── logs/                # Log files (auto-created)
```

## 🚀 Setup Instructions

### Step 1: Get API Credentials

1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com)
2. Sign up or log in with your account
3. Generate API Key and Secret Key
4. **Save them securely** - you'll need them in the next step

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure API Credentials

Open `config.py` and replace the placeholder values with your actual API credentials:

```python
API_KEY = "your_actual_api_key_here"
API_SECRET = "your_actual_secret_key_here"
```

**⚠️ IMPORTANT:** Never share your `config.py` file or commit it to version control!

## 📖 Usage

### Basic Command Structure

```bash
python trading_bot.py --symbol <SYMBOL> --side <BUY/SELL> --type <MARKET/LIMIT> --quantity <QTY> [--price <PRICE>]
```

### Examples

#### 1. Place a MARKET BUY Order

```bash
python trading_bot.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**What this does:**
- Buys 0.001 BTC at the current market price
- Executes immediately

#### 2. Place a MARKET SELL Order

```bash
python trading_bot.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

**What this does:**
- Sells 0.01 ETH at the current market price
- Executes immediately

#### 3. Place a LIMIT BUY Order

```bash
python trading_bot.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 45000
```

**What this does:**
- Places an order to buy 0.001 BTC at $45,000
- Only executes when price reaches $45,000 or lower

#### 4. Place a LIMIT SELL Order

```bash
python trading_bot.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

**What this does:**
- Places an order to sell 0.001 BTC at $50,000
- Only executes when price reaches $50,000 or higher

## 🎯 Command Line Arguments

| Argument | Required | Description | Example |
|----------|----------|-------------|---------|
| `--symbol` | ✅ Yes | Trading pair | `BTCUSDT`, `ETHUSDT` |
| `--side` | ✅ Yes | Order side | `BUY` or `SELL` |
| `--type` | ✅ Yes | Order type | `MARKET` or `LIMIT` |
| `--quantity` | ✅ Yes | Order quantity | `0.001`, `0.01` |
| `--price` | ⚠️ For LIMIT | Price (required for LIMIT orders) | `45000`, `3000` |

## 📝 How It Works

### 1. **Input Validation**
- Checks if all required fields are provided
- Validates that LIMIT orders have a price
- Ensures quantity and price are positive numbers

### 2. **Order Summary**
- Displays what order will be placed
- Gives you a chance to review before submission

### 3. **API Communication**
- Connects to Binance Futures Testnet
- Signs the request with your API credentials
- Sends the order to the exchange

### 4. **Response Handling**
- Shows order details (Order ID, status, executed quantity)
- Logs everything to a file for your records
- Displays clear success or error messages

## 📊 Understanding the Output

### Successful Order

```
==================================================
📋 ORDER SUMMARY
==================================================
Symbol:      BTCUSDT
Side:        BUY
Order Type:  MARKET
Quantity:    0.001
==================================================

==================================================
✅ ORDER PLACED SUCCESSFULLY
==================================================
Order ID:       12345678
Status:         FILLED
Executed Qty:   0.001
Avg Price:      46500.50
Time:           1706789012345
==================================================
```

### Failed Order

```
❌ ORDER FAILED: API Error 400: {"code":-1111,"msg":"Precision is over the maximum defined for this asset."}
```

## 📁 Logging

All activity is logged to files in the `logs/` directory:

- **Location:** `logs/trading_bot_YYYYMMDD.log`
- **Contains:** API requests, responses, errors, and timestamps
- **Useful for:** Debugging and keeping records of your trades

## 🛡️ Error Handling

The bot handles various error scenarios:

- ❌ Missing API credentials
- ❌ Invalid input (negative quantities, missing price for LIMIT orders)
- ❌ Network connectivity issues
- ❌ API errors (invalid symbol, insufficient balance, etc.)
- ❌ Timeout errors

## 🔍 Code Structure Explained

### `trading_bot.py` (Main Application)
- Handles command-line arguments
- Validates user input
- Displays order information
- Coordinates the order placement process

### `binance_client.py` (API Client)
- Manages all communication with Binance API
- Generates signatures for authenticated requests
- Handles HTTP requests and responses
- Processes errors from the API

### `logger_config.py` (Logging)
- Sets up file and console logging
- Creates log files with timestamps
- Formats log messages for readability

### `config.py` (Configuration)
- Stores API credentials
- Defines the testnet URL
- Should be kept private and secure

## 🧪 Testing Your Setup

To verify everything is working, try placing a small market order:

```bash
python trading_bot.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

If successful, you should see the order summary and confirmation!

## ⚠️ Important Notes

1. **Testnet Only:** This bot is configured for Binance Futures **TESTNET** - no real money is involved
2. **API Security:** Never share your API keys or commit `config.py` to version control
3. **Quantity Precision:** Different symbols have different minimum quantities and precision requirements
4. **Rate Limits:** Binance API has rate limits - don't send too many requests too quickly

## 🆘 Troubleshooting

### "API_KEY and API_SECRET must be set in config.py"
- Open `config.py` and add your actual API credentials

### "API Error 400: Precision is over the maximum"
- Reduce the number of decimal places in your quantity
- Check the symbol's minimum quantity requirements

### "Connection error - unable to reach Binance API"
- Check your internet connection
- Verify the testnet is accessible

### "Request timeout"
- Your internet connection may be slow
- Try again in a few moments

## 📚 Learning Points

This project demonstrates:
- **API Authentication** using HMAC-SHA256 signatures
- **Clean Code Architecture** with separation of concerns
- **CLI Development** using argparse
- **Error Handling** and input validation
- **Logging** for debugging and record-keeping
- **REST API Integration** with external services

## 🎓 Next Steps

Once you're comfortable with this bot, you could:
- Add order cancellation functionality
- Implement position tracking
- Add stop-loss and take-profit orders
- Create a simple trading strategy
- Build a web interface

---

**Happy Trading! 🚀**

*Remember: This is for educational purposes on testnet only. Always test thoroughly before using real funds.*

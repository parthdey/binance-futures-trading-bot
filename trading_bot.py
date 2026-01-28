"""
Binance Futures Testnet Trading Bot
A simple CLI application for placing orders on Binance Futures Testnet
"""

import argparse
import sys
from binance_client import BinanceClient
from logger_config import setup_logger

# Initialize logger
logger = setup_logger()


def validate_inputs(args):
    """
    Validate user inputs before placing order
    """
    # Check if LIMIT order has price
    if args.order_type == 'LIMIT' and args.price is None:
        logger.error("LIMIT orders require a price")
        print("❌ Error: LIMIT orders must include --price")
        return False
    
    # Validate quantity is positive
    if args.quantity <= 0:
        logger.error(f"Invalid quantity: {args.quantity}")
        print("❌ Error: Quantity must be greater than 0")
        return False
    
    # Validate price for LIMIT orders
    if args.order_type == 'LIMIT' and args.price <= 0:
        logger.error(f"Invalid price: {args.price}")
        print("❌ Error: Price must be greater than 0")
        return False
    
    return True


def print_order_summary(symbol, side, order_type, quantity, price=None):
    """
    Print a summary of the order being placed
    """
    print("\n" + "="*50)
    print("📋 ORDER SUMMARY")
    print("="*50)
    print(f"Symbol:      {symbol}")
    print(f"Side:        {side}")
    print(f"Order Type:  {order_type}")
    print(f"Quantity:    {quantity}")
    if price:
        print(f"Price:       {price}")
    print("="*50 + "\n")


def print_order_response(response):
    """
    Print the order response in a readable format
    """
    print("\n" + "="*50)
    print("✅ ORDER PLACED SUCCESSFULLY")
    print("="*50)
    print(f"Order ID:       {response.get('orderId', 'N/A')}")
    print(f"Status:         {response.get('status', 'N/A')}")
    print(f"Executed Qty:   {response.get('executedQty', 'N/A')}")
    
    # For market orders, avgPrice might be in the response
    if 'avgPrice' in response and response['avgPrice']:
        print(f"Avg Price:      {response['avgPrice']}")
    
    print(f"Time:           {response.get('updateTime', 'N/A')}")
    print("="*50 + "\n")


def main():
    """
    Main function to handle CLI and order placement
    """
    # Set up argument parser
    parser = argparse.ArgumentParser(
        description='Binance Futures Testnet Trading Bot',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Place a market BUY order
  python trading_bot.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  # Place a limit SELL order
  python trading_bot.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 45000
        '''
    )
    
    parser.add_argument('--symbol', required=True, help='Trading pair (e.g., BTCUSDT)')
    parser.add_argument('--side', required=True, choices=['BUY', 'SELL'], help='Order side')
    parser.add_argument('--type', dest='order_type', required=True, 
                       choices=['MARKET', 'LIMIT'], help='Order type')
    parser.add_argument('--quantity', required=True, type=float, help='Order quantity')
    parser.add_argument('--price', type=float, help='Price (required for LIMIT orders)')
    
    # Parse arguments
    args = parser.parse_args()
    
    logger.info("="*60)
    logger.info("Starting new order placement")
    logger.info(f"Symbol: {args.symbol}, Side: {args.side}, Type: {args.order_type}, Qty: {args.quantity}")
    
    # Validate inputs
    if not validate_inputs(args):
        sys.exit(1)
    
    # Print order summary
    print_order_summary(args.symbol, args.side, args.order_type, args.quantity, args.price)
    
    try:
        # Initialize Binance client
        client = BinanceClient()
        
        # Place the order
        logger.info(f"Attempting to place {args.order_type} order")
        response = client.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Print success response
        print_order_response(response)
        logger.info(f"Order placed successfully. Order ID: {response.get('orderId')}")
        
    except Exception as e:
        print(f"\n❌ ORDER FAILED: {str(e)}\n")
        logger.error(f"Order placement failed: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
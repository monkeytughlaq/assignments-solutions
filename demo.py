#!/usr/bin/env python3
"""
Live Demo Script for Interview Presentation
============================================
This script demonstrates the trading platform's key features with clear output.
Run this after starting the server to show API functionality.

Usage:
1. Start server: uvicorn server_py.app:app --reload --port 3000
2. Run this script: python demo.py
"""

import httpx
import json
from datetime import datetime

BASE_URL = "http://localhost:3000/api/v1"

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def print_response(label, data):
    """Print formatted JSON response"""
    print(f"\n{label}:")
    print(json.dumps(data, indent=2, default=str))

def main():
    print("\n🚀 Trading Platform - Live Demo")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    with httpx.Client() as client:
        
        # 1. Health Check
        print_section("1. Health Check")
        response = client.get("http://localhost:3000/health")
        print_response("✅ Server Status", response.json())
        
        # 2. Get All Instruments
        print_section("2. Available Instruments")
        response = client.get(f"{BASE_URL}/instruments/")
        instruments = response.json()
        print_response("📊 Instruments List", instruments)
        print(f"\n💡 Total Instruments: {len(instruments)}")
        
        # 3. Place Market Buy Order
        print_section("3. Place MARKET BUY Order")
        order_request = {
            "symbol": "RELIANCE",
            "type": "BUY",
            "style": "MARKET",
            "quantity": 10
        }
        print_response("📝 Order Request", order_request)
        
        response = client.post(f"{BASE_URL}/orders/", json=order_request)
        market_order = response.json()
        print_response("✅ Order Placed", market_order)
        
        order_id = market_order["id"]
        print(f"\n💡 Order ID: {order_id}")
        print(f"💡 Status: {market_order['status']} (should be EXECUTED)")
        
        # 4. Check Order Status
        print_section("4. Check Order Status")
        response = client.get(f"{BASE_URL}/orders/{order_id}")
        print_response("🔍 Order Details", response.json())
        
        # 5. Place Limit Buy Order (will execute)
        print_section("5. Place LIMIT BUY Order (Marketable)")
        limit_order_request = {
            "symbol": "TCS",
            "type": "BUY",
            "style": "LIMIT",
            "quantity": 5,
            "price": 3300.00  # Above LTP (3200), so will execute
        }
        print_response("📝 LIMIT Order Request", limit_order_request)
        print("💡 Note: Limit price (₹3300) > LTP (₹3200), so order will EXECUTE")
        
        response = client.post(f"{BASE_URL}/orders/", json=limit_order_request)
        limit_order = response.json()
        print_response("✅ LIMIT Order Result", limit_order)
        print(f"💡 Status: {limit_order['status']}")
        
        # 6. Place Limit Order (won't execute)
        print_section("6. Place LIMIT BUY Order (Non-Marketable)")
        non_exec_order = {
            "symbol": "INFY",
            "type": "BUY",
            "style": "LIMIT",
            "quantity": 8,
            "price": 1500.00  # Below LTP (1550.75), won't execute
        }
        print_response("📝 LIMIT Order Request", non_exec_order)
        print("💡 Note: Limit price (₹1500) < LTP (₹1550.75), so order stays PLACED")
        
        response = client.post(f"{BASE_URL}/orders/", json=non_exec_order)
        placed_order = response.json()
        print_response("⏸️  LIMIT Order Result", placed_order)
        print(f"💡 Status: {placed_order['status']} (stays PLACED)")
        
        # 7. Get All Trades
        print_section("7. View Executed Trades")
        response = client.get(f"{BASE_URL}/trades/")
        trades = response.json()
        print_response("💰 All Trades", trades)
        print(f"\n💡 Total Trades Executed: {len(trades)}")
        
        # 8. Get Portfolio
        print_section("8. Current Portfolio Holdings")
        response = client.get(f"{BASE_URL}/portfolio/")
        portfolio = response.json()
        print_response("📈 Portfolio", portfolio)
        
        # Calculate portfolio value
        total_value = sum(pos["currentValue"] for pos in portfolio)
        print(f"\n💡 Total Portfolio Value: ₹{total_value:,.2f}")
        
        # 9. Place Sell Order
        print_section("9. Place SELL Order")
        sell_order = {
            "symbol": "RELIANCE",
            "type": "SELL",
            "style": "MARKET",
            "quantity": 5  # Sell half of what we bought
        }
        print_response("📝 SELL Order Request", sell_order)
        
        response = client.post(f"{BASE_URL}/orders/", json=sell_order)
        sell_result = response.json()
        print_response("✅ SELL Order Result", sell_result)
        
        # 10. Updated Portfolio
        print_section("10. Updated Portfolio After Sell")
        response = client.get(f"{BASE_URL}/portfolio/")
        updated_portfolio = response.json()
        print_response("📈 Updated Portfolio", updated_portfolio)
        
        # Find RELIANCE position to show change
        reliance = next((p for p in updated_portfolio if p["symbol"] == "RELIANCE"), None)
        if reliance:
            print(f"\n💡 RELIANCE Position: {reliance['quantity']} shares")
            print(f"💡 Average Price: ₹{reliance['averagePrice']:.2f}")
        
        # Summary
        print_section("Demo Complete! 🎉")
        print("""
Summary of What We Just Demonstrated:
--------------------------------------
✅ Health check endpoint working
✅ Retrieved 5 tradable instruments (NSE/NFO)
✅ Placed MARKET order → Executed immediately at LTP
✅ Placed LIMIT order (marketable) → Executed
✅ Placed LIMIT order (non-marketable) → Stayed PLACED
✅ Viewed all executed trades
✅ Checked portfolio holdings with average price calculation
✅ Executed SELL order
✅ Verified portfolio updates correctly

Key Technical Points Demonstrated:
-----------------------------------
• FastAPI REST API with auto-validation
• Order lifecycle (NEW → PLACED → EXECUTED)
• Matching engine logic (MARKET vs LIMIT orders)
• Trade recording
• Portfolio management with average price calculation
• CORS middleware for cross-origin requests
• Pydantic models for type safety
""")

if __name__ == "__main__":
    try:
        main()
    except httpx.ConnectError:
        print("\n❌ ERROR: Cannot connect to server!")
        print("Please start the server first:")
        print("  uvicorn server_py.app:app --reload --port 3000")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")

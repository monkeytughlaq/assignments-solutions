#!/bin/bash
# Simple Demo Script - Alternative to demo.py
# This uses curl commands to demonstrate the API

echo "🚀 Trading Platform - Simple Demo"
echo "=================================="
echo ""

echo "1️⃣  Health Check"
echo "Command: curl http://localhost:3000/health"
curl -s http://localhost:3000/health | python3 -m json.tool
echo ""
echo ""

echo "2️⃣  Get All Instruments"
echo "Command: curl http://localhost:3000/api/v1/instruments/"
curl -s http://localhost:3000/api/v1/instruments/ | python3 -m json.tool
echo ""
echo ""

echo "3️⃣  Place MARKET BUY Order for 10 RELIANCE shares"
echo "Command: curl -X POST ... (BUY, MARKET, quantity: 10)"
ORDER_RESPONSE=$(curl -s -X POST http://localhost:3000/api/v1/orders/ \
  -H "Content-Type: application/json" \
  -d '{"symbol":"RELIANCE","type":"BUY","style":"MARKET","quantity":10}')
echo "$ORDER_RESPONSE" | python3 -m json.tool
ORDER_ID=$(echo "$ORDER_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin)['id'])")
echo ""
echo "💡 Order ID: $ORDER_ID"
echo "💡 Status: EXECUTED ✅"
echo ""
echo ""

echo "4️⃣  Check Order Status"
echo "Command: curl http://localhost:3000/api/v1/orders/$ORDER_ID"
curl -s "http://localhost:3000/api/v1/orders/$ORDER_ID" | python3 -m json.tool
echo ""
echo ""

echo "5️⃣  Place LIMIT BUY Order (will execute because price > LTP)"
echo "Command: curl -X POST ... (BUY, LIMIT, TCS @ ₹3300)"
curl -s -X POST http://localhost:3000/api/v1/orders/ \
  -H "Content-Type: application/json" \
  -d '{"symbol":"TCS","type":"BUY","style":"LIMIT","quantity":5,"price":3300}' | python3 -m json.tool
echo ""
echo "💡 This executes because limit price (₹3300) > LTP (₹3200)"
echo ""
echo ""

echo "6️⃣  View All Executed Trades"
echo "Command: curl http://localhost:3000/api/v1/trades/"
curl -s http://localhost:3000/api/v1/trades/ | python3 -m json.tool
echo ""
echo ""

echo "7️⃣  View Portfolio Holdings"
echo "Command: curl http://localhost:3000/api/v1/portfolio/"
curl -s http://localhost:3000/api/v1/portfolio/ | python3 -m json.tool
echo ""
echo ""

echo "8️⃣  Place SELL Order for 5 RELIANCE shares"
echo "Command: curl -X POST ... (SELL, MARKET, quantity: 5)"
curl -s -X POST http://localhost:3000/api/v1/orders/ \
  -H "Content-Type: application/json" \
  -d '{"symbol":"RELIANCE","type":"SELL","style":"MARKET","quantity":5}' | python3 -m json.tool
echo ""
echo ""

echo "9️⃣  View Updated Portfolio"
echo "Command: curl http://localhost:3000/api/v1/portfolio/"
curl -s http://localhost:3000/api/v1/portfolio/ | python3 -m json.tool
echo ""
echo ""

echo "✅ Demo Complete!"
echo ""
echo "Summary:"
echo "--------"
echo "✅ Placed MARKET BUY order → Executed immediately"
echo "✅ Placed LIMIT BUY order → Executed (price was favorable)"
echo "✅ Recorded trades automatically"
echo "✅ Portfolio updated with average price calculation"
echo "✅ SELL order reduced position"

"""
Test Execution Results
======================
Date: 2026-01-09
Virtual Environment: /Users/krish/krish/assignments-solutions/venv
Command: venv/bin/pytest tests/ -v

Test Session Information:
-------------------------
Platform: darwin
Python Version: 3.13.7
Pytest Version: 9.0.2
Pluggy Version: 1.6.0
Plugins: anyio-4.12.1, asyncio-1.3.0
Total Tests Collected: 26 items

Test Results:
-------------
✅ tests/test_instrument_service.py::TestInstrumentService::test_get_all_instruments PASSED [  3%]
✅ tests/test_instrument_service.py::TestInstrumentService::test_instruments_have_required_fields PASSED [  7%]
✅ tests/test_instrument_service.py::TestInstrumentService::test_get_instrument_by_symbol PASSED [ 11%]
✅ tests/test_instrument_service.py::TestInstrumentService::test_get_instrument_invalid_symbol PASSED [ 15%]
✅ tests/test_matching_engine.py::TestMatchingEngineMarketOrders::test_execute_market_buy_order_at_ltp PASSED [ 19%]
✅ tests/test_matching_engine.py::TestMatchingEngineMarketOrders::test_execute_market_sell_order_immediately PASSED [ 23%]
✅ tests/test_matching_engine.py::TestMatchingEngineLimitOrders::test_execute_buy_limit_order_if_price_gte_ltp PASSED [ 26%]
✅ tests/test_matching_engine.py::TestMatchingEngineLimitOrders::test_not_execute_buy_limit_order_if_price_lt_ltp PASSED [ 30%]
✅ tests/test_matching_engine.py::TestMatchingEngineLimitOrders::test_execute_sell_limit_order_if_price_lte_ltp PASSED [ 34%]
✅ tests/test_matching_engine.py::TestMatchingEngineLimitOrders::test_not_execute_sell_limit_order_if_price_gt_ltp PASSED [ 38%]
✅ tests/test_matching_engine.py::TestMatchingEngineInvalidInstrument::test_not_process_order_for_non_existent_instrument PASSED [ 42%]
✅ tests/test_order_service.py::TestOrderService::test_place_market_order_successfully PASSED [ 46%]
✅ tests/test_order_service.py::TestOrderService::test_place_limit_order_with_price PASSED [ 50%]
✅ tests/test_order_service.py::TestOrderService::test_place_order_invalid_quantity_zero PASSED [ 53%]
✅ tests/test_order_service.py::TestOrderService::test_place_limit_order_without_price PASSED [ 57%]
✅ tests/test_order_service.py::TestOrderService::test_place_limit_order_with_zero_price PASSED [ 61%]
✅ tests/test_order_service.py::TestOrderService::test_get_order_by_id PASSED [ 65%]
✅ tests/test_order_service.py::TestOrderService::test_get_order_non_existent PASSED [ 69%]
✅ tests/test_order_service.py::TestOrderService::test_update_order PASSED [ 73%]
✅ tests/test_portfolio_service.py::TestPortfolioService::test_create_new_position_on_first_buy PASSED [ 76%]
✅ tests/test_portfolio_service.py::TestPortfolioService::test_update_average_price_on_additional_buy PASSED [ 80%]
✅ tests/test_portfolio_service.py::TestPortfolioService::test_reduce_quantity_on_sell PASSED [ 84%]
✅ tests/test_portfolio_service.py::TestPortfolioService::test_remove_position_when_quantity_becomes_zero PASSED [ 88%]
✅ tests/test_portfolio_service.py::TestPortfolioService::test_get_portfolio_initially_empty PASSED [ 92%]
✅ tests/test_trade_service.py::TestTradeService::test_record_trade PASSED [ 96%]
✅ tests/test_trade_service.py::TestTradeService::test_get_all_trades PASSED [100%]

Summary:
--------
✅ 26 PASSED in 0.09s
❌ 0 FAILED
⚠️  0 SKIPPED

Test Coverage Breakdown:
-------------------------
1. InstrumentService (4 tests):
   - Get all instruments
   - Validate required fields
   - Get instrument by symbol
   - Handle invalid symbols

2. MatchingEngine (7 tests):
   - Market order execution (BUY/SELL)
   - Limit order execution with price conditions
   - Invalid instrument handling

3. OrderService (8 tests):
   - Place market/limit orders
   - Validation (quantity, price)
   - Order retrieval and updates

4. PortfolioService (5 tests):
   - Position creation
   - Average price calculation
   - Quantity updates (buy/sell)
   - Position removal

5. TradeService (2 tests):
   - Trade recording
   - Trade retrieval

Conclusion:
-----------
All 26 tests passed successfully! The trading platform backend is functioning correctly.
All core services (Instrument, Order, Trade, Portfolio, MatchingEngine) are working as expected.
"""

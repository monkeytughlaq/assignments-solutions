# Trading Wrapper SDK

A simplified trading platform backend built with **Python/FastAPI**.

## Quick Start

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run tests (26+ pytest tests)
pytest tests/ -v

# Start server
python server_py/main.py

# Or with auto-reload for development
uvicorn server_py.app:app --reload --port 3000
```

Server runs on `http://localhost:3000`  
Interactive API docs at `http://localhost:3000/docs`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/instruments` | List all tradable instruments |
| POST | `/api/v1/orders` | Place a new order |
| GET | `/api/v1/orders/:id` | Get order status |
| GET | `/api/v1/trades` | Get executed trades |
| GET | `/api/v1/portfolio` | Get portfolio holdings |

## SDK Usage

```typescript
import { TradingClient, OrderType, OrderStyle } from './sdk/src';

const client = new TradingClient('http://localhost:3000/api/v1');

// Get instruments
const instruments = await client.getInstruments();

// Place order
const order = await client.placeOrder({
  symbol: 'RELIANCE',
  type: OrderType.BUY,
  style: OrderStyle.MARKET,
  quantity: 10
});

// Check order status
const status = await client.getOrder(order.id);

// Get portfolio
const portfolio = await client.getPortfolio();
```

## Sample curl Commands

```bash
# Get instruments
curl http://localhost:3000/api/v1/instruments

# Place order
curl -X POST http://localhost:3000/api/v1/orders \
  -H "Content-Type: application/json" \
  -d '{"symbol":"RELIANCE","type":"BUY","style":"MARKET","quantity":10}'

# Get order
curl http://localhost:3000/api/v1/orders/{orderId}

# Get trades
curl http://localhost:3000/api/v1/trades

# Get portfolio
curl http://localhost:3000/api/v1/portfolio
```

## Project Structure

```
├── server_py/          # Python/FastAPI Backend
│   ├── models/         # Pydantic models
│   ├── services/       # Business logic
│   ├── routes/         # FastAPI routers
│   ├── app.py          # FastAPI application
│   └── main.py         # Entry point
├── client/             # React frontend
├── sdk/src/            # TypeScript Client SDK
├── tests/              # Pytest tests (26+ tests)
│   ├── test_instrument_service.py
│   ├── test_order_service.py
│   ├── test_trade_service.py
│   ├── test_portfolio_service.py
│   └── test_matching_engine.py
├── requirements.txt    # Python dependencies
├── venv/               # Python virtual environment
└── README.md
```

## Assumptions

1. **Authentication**: Mocked (single user, no auth headers required)
2. **Storage**: In-memory dictionaries and lists (data resets on restart)
3. **Matching**: MARKET orders execute immediately at LTP; LIMIT orders execute if price is marketable
4. **Instruments**: Hardcoded list of 5 NSE/NFO instruments

## Tests

```bash
pytest tests/ -v              # Run all tests
pytest tests/ --cov=server_py  # With coverage report
```

**Test Coverage:** 26+ tests covering:
- InstrumentService
- OrderService (including validation edge cases)
- TradeService
- PortfolioService (average price calculation)
- MatchingEngine (MARKET/LIMIT order execution)

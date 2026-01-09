import { useState, useEffect } from 'react';
import { api } from './api';
import type { Instrument, Trade, PortfolioPosition } from './types';
import { OrderType, OrderStyle } from './types';
import './App.css';

function App() {
  const [instruments, setInstruments] = useState<Instrument[]>([]);
  const [trades, setTrades] = useState<Trade[]>([]);
  const [portfolio, setPortfolio] = useState<PortfolioPosition[]>([]);
  const [loading, setLoading] = useState(true);

  // Order form state
  const [selectedSymbol, setSelectedSymbol] = useState('');
  const [orderStyle, setOrderStyle] = useState<OrderStyle>(OrderStyle.MARKET);
  const [quantity, setQuantity] = useState('');
  const [price, setPrice] = useState('');
  const [message, setMessage] = useState<{ type: 'success' | 'error'; text: string } | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const fetchData = async () => {
    try {
      const [instrumentsData, tradesData, portfolioData] = await Promise.all([
        api.getInstruments(),
        api.getTrades(),
        api.getPortfolio(),
      ]);
      setInstruments(instrumentsData);
      setTrades(tradesData);
      setPortfolio(portfolioData);
      if (!selectedSymbol && instrumentsData.length > 0) {
        setSelectedSymbol(instrumentsData[0].symbol);
      }
    } catch (err) {
      console.error('Failed to fetch data:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const placeOrder = async (type: OrderType) => {
    if (!selectedSymbol || !quantity) return;

    setSubmitting(true);
    setMessage(null);

    try {
      const order = await api.placeOrder({
        symbol: selectedSymbol,
        type,
        style: orderStyle,
        quantity: parseInt(quantity),
        price: orderStyle === OrderStyle.LIMIT ? parseFloat(price) : undefined,
      });

      if (order.status === 'EXECUTED') {
        setMessage({ type: 'success', text: `Order ${order.id.slice(0, 8)}... EXECUTED successfully!` });
      } else {
        setMessage({ type: 'success', text: `Order ${order.id.slice(0, 8)}... PLACED (Pending Execution)` });
      }
      setQuantity('');
      setPrice('');

      // Refresh data
      await fetchData();
    } catch (err: any) {
      setMessage({ type: 'error', text: err.message || 'Failed to place order' });
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading trading platform...</div>;
  }

  return (
    <div className="app">
      <header className="header">
        <h1>Trading SDK</h1>
        <p>A simple trading platform demo</p>
      </header>

      <div className="dashboard">
        {/* Instruments Panel */}
        <div className="card">
          <div className="card-header">
            <h2>Market Watch</h2>
            <button className="refresh-btn" onClick={fetchData}>↻ Refresh</button>
          </div>
          <table className="instruments-table">
            <thead>
              <tr>
                <th>Symbol</th>
                <th>Exchange</th>
                <th>Type</th>
                <th>LTP</th>
              </tr>
            </thead>
            <tbody>
              {instruments.map(inst => (
                <tr key={inst.symbol}>
                  <td className="symbol">{inst.symbol}</td>
                  <td><span className="exchange">{inst.exchange}</span></td>
                  <td className={inst.instrumentType === 'EQUITY' ? 'type-equity' : 'type-derivative'}>
                    {inst.instrumentType}
                  </td>
                  <td className="price">₹{inst.lastTradedPrice.toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Order Form */}
        <div className="card">
          <h2>Place Order</h2>

          {message && (
            <div className={`message ${message.type}`}>
              {message.text}
            </div>
          )}

          <div className="order-form">
            <div className="form-group">
              <label>Symbol</label>
              <select
                value={selectedSymbol}
                onChange={(e) => setSelectedSymbol(e.target.value)}
              >
                {instruments.map(inst => (
                  <option key={inst.symbol} value={inst.symbol}>
                    {inst.symbol} - ₹{inst.lastTradedPrice}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label>Order Style</label>
                <select
                  value={orderStyle}
                  onChange={(e) => setOrderStyle(e.target.value as OrderStyle)}
                >
                  <option value={OrderStyle.MARKET}>MARKET</option>
                  <option value={OrderStyle.LIMIT}>LIMIT</option>
                </select>
              </div>

              <div className="form-group">
                <label>Quantity</label>
                <input
                  type="number"
                  value={quantity}
                  onChange={(e) => setQuantity(e.target.value)}
                  placeholder="Enter quantity"
                  min="1"
                />
              </div>
            </div>

            {orderStyle === OrderStyle.LIMIT && (
              <div className="form-group">
                <label>Limit Price</label>
                <input
                  type="number"
                  value={price}
                  onChange={(e) => setPrice(e.target.value)}
                  placeholder="Enter limit price"
                  step="0.01"
                />
              </div>
            )}

            <div className="btn-group">
              <button
                className="btn btn-buy"
                onClick={() => placeOrder(OrderType.BUY)}
                disabled={submitting || !quantity}
              >
                BUY
              </button>
              <button
                className="btn btn-sell"
                onClick={() => placeOrder(OrderType.SELL)}
                disabled={submitting || !quantity}
              >
                SELL
              </button>
            </div>
          </div>
        </div>

        {/* Trades Panel */}
        <div className="card">
          <div className="card-header">
            <h2>Recent Trades</h2>
          </div>
          {trades.length === 0 ? (
            <div className="empty-state">No trades yet. Place an order to see trades here.</div>
          ) : (
            trades.slice(-5).reverse().map(trade => (
              <div key={trade.id} className="list-item">
                <div className="list-item-left">
                  <span className={`badge ${trade.side === OrderType.BUY ? 'badge-buy' : 'badge-sell'}`}>
                    {trade.side}
                  </span>
                  <span className="symbol">{trade.symbol}</span>
                </div>
                <div className="list-item-right">
                  <div className="quantity">{trade.quantity} @ ₹{trade.price.toFixed(2)}</div>
                  <div className="secondary">ID: {trade.id.slice(0, 8)}...</div>
                </div>
              </div>
            ))
          )}
        </div>

        {/* Portfolio Panel */}
        <div className="card">
          <div className="card-header">
            <h2>Portfolio</h2>
          </div>
          {portfolio.length === 0 ? (
            <div className="empty-state">No positions. Buy some stocks!</div>
          ) : (
            portfolio.map(pos => (
              <div key={pos.symbol} className="list-item">
                <div className="list-item-left">
                  <span className="symbol">{pos.symbol}</span>
                </div>
                <div className="list-item-right">
                  <div className="quantity">{pos.quantity} shares</div>
                  <div className="secondary">
                    Avg: ₹{pos.averagePrice.toFixed(2)} | Value: ₹{pos.currentValue.toFixed(2)}
                  </div>
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}

export default App;

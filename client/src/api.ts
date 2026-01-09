import type { Instrument, Order, Trade, PortfolioPosition, OrderRequest } from './types';

const API_BASE = '/api/v1';

export const api = {
    async getInstruments(): Promise<Instrument[]> {
        const res = await fetch(`${API_BASE}/instruments/`);
        return res.json();
    },

    async placeOrder(order: OrderRequest): Promise<Order> {
        const res = await fetch(`${API_BASE}/orders/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(order),
        });
        if (!res.ok) {
            const error = await res.json();
            throw new Error(error.error || 'Failed to place order');
        }
        return res.json();
    },

    async getTrades(): Promise<Trade[]> {
        const res = await fetch(`${API_BASE}/trades/`);
        return res.json();
    },

    async getPortfolio(): Promise<PortfolioPosition[]> {
        const res = await fetch(`${API_BASE}/portfolio/`);
        return res.json();
    },
};

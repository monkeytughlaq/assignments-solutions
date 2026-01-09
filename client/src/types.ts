// Types matching backend models

export interface Instrument {
    symbol: string;
    exchange: string;
    instrumentType: 'EQUITY' | 'DERIVATIVE';
    lastTradedPrice: number;
}

export const OrderType = {
    BUY: 'BUY',
    SELL: 'SELL',
} as const;
export type OrderType = typeof OrderType[keyof typeof OrderType];

export const OrderStyle = {
    MARKET: 'MARKET',
    LIMIT: 'LIMIT',
} as const;
export type OrderStyle = typeof OrderStyle[keyof typeof OrderStyle];

export const OrderStatus = {
    NEW: 'NEW',
    PLACED: 'PLACED',
    EXECUTED: 'EXECUTED',
    CANCELLED: 'CANCELLED',
    REJECTED: 'REJECTED',
} as const;
export type OrderStatus = typeof OrderStatus[keyof typeof OrderStatus];

export interface Order {
    id: string;
    symbol: string;
    type: OrderType;
    style: OrderStyle;
    quantity: number;
    price?: number;
    status: OrderStatus;
    filledQuantity: number;
    timestamp: Date;
}

export interface Trade {
    id: string;
    orderId: string;
    symbol: string;
    quantity: number;
    price: number;
    timestamp: Date;
    side: OrderType;
}

export interface PortfolioPosition {
    symbol: string;
    quantity: number;
    averagePrice: number;
    currentValue: number;
}

export interface OrderRequest {
    symbol: string;
    type: OrderType | string;
    style: OrderStyle | string;
    quantity: number;
    price?: number;
}

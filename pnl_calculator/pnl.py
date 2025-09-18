from collections import deque

class PnL:
    def __init__(self, method="fifo"):
        self.method = method
        # set of deque for price and qty
        self.shares = {} 

    def process_trades(self, trades):
        results = []
        for ts, symbol, bs, price, qty in trades:
            if symbol not in self.shares:
                self.shares[symbol] = deque()
            
            if bs == "B": 
                self.shares[symbol].append((price, qty))
            else: 
                pnl = self.sell_shares(symbol, price, qty)
                results.append((ts, symbol, pnl))
            
        return results

    def sell_shares(self, symbol, price, qty):
        pnl = 0.0
        curr_shares = self.shares[symbol]

        while qty > 0 and curr_shares:
            if self.method == "fifo":
                buy_price, buy_qty = curr_shares.popleft()
            else:
                buy_price, buy_qty = curr_shares.pop()

            matching_qty = min(qty, buy_qty)
            pnl += matching_qty * (price - buy_price)
            qty -= matching_qty

            if matching_qty < buy_qty:
                leftover = buy_qty - matching_qty
                if self.method == "fifo":
                    curr_shares.appendleft((buy_price, leftover))
                else:
                    curr_shares.append((buy_price, leftover))
            
        return pnl

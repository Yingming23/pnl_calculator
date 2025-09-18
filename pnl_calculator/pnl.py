from collections import deque, defaultdict

class PnL:
    def __init__(self, method="fifo"):
        self.method = method
        self.buys = defaultdict(deque)
        self.sells = defaultdict(deque)

    def process_trades(self, trades):

        results = []
        for ts, symbol, bs, price, qty in trades:
            if bs == "B":
                pnl, cleared_qty = self.clear_against(self.sells[symbol], price, qty, True)
                if cleared_qty > 0:
                    results.append((ts, symbol, round(pnl, 2)))
                leftover = qty - cleared_qty
                if leftover > 0:
                    self.buys[symbol].append((price, leftover))
            else:  
                pnl, cleared_qty = self.clear_against(self.buys[symbol], price, qty, False)
                if cleared_qty > 0:
                    results.append((ts, symbol, round(pnl, 2)))
                leftover = qty - cleared_qty
                if leftover > 0:
                    self.sells[symbol].append((price, leftover))
        return results

    def clear_against(self, shares, incoming_price, incoming_qty, incoming_is_buy):

        pnl = 0.0
        qty_left = incoming_qty
        cleared_total = 0

        while qty_left > 0 and shares:
            price0, qty0 = shares.popleft() if self.method == "fifo" else shares.pop()
            matched = min(qty_left, qty0)

            if incoming_is_buy:
                pnl += matched * (price0 - incoming_price)
            else:
                pnl += matched * (incoming_price - price0)

            qty_left -= matched
            cleared_total += matched
            leftover = qty0 - matched
            if leftover > 0:
                if self.method == "fifo":
                    shares.appendleft((price0, leftover))
                else:
                    shares.append((price0, leftover))

                break 

        return pnl, cleared_total
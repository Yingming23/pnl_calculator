import csv
import sys

def read_trades(filename):
    trades = []
    with open(filename, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            trades.append((
                int(row["TIMESTAMP"]),
                row["SYMBOL"],
                row["BUY_OR_SELL"],
                float(row["PRICE"]),
                int(row["QUANTITY"])
            ))
    return trades

def print_pnl(results):
    writer = csv.writer(sys.stdout)
    writer.writerow(["TIMESTAMP", "SYMBOL", "PNL"])
    for ts, symbol, pnl in results:
        writer.writerow([ts, symbol, f"{pnl:.2f}"])
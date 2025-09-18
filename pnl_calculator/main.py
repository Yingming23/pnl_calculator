import sys
from .utils import read_trades, print_pnl
from .pnl import PnL

def main():
    if len(sys.argv) != 3:
        print("Usage: python -m pnl_calculator.main <input_file.csv> <fifo|lifo>")
        sys.exit(1)

    input_file = sys.argv[1]
    accounting_method = sys.argv[2]

    if accounting_method not in ("fifo", "lifo"):
        print("Error: Accounting method must be either 'fifo' or 'lifo'")
        sys.exit(1)

    trades = read_trades(input_file)
    pnl_calculator = PnL(accounting_method)
    result = pnl_calculator.process_trades(trades)

    print_pnl(result)

if __name__ == "__main__":
    main()

    
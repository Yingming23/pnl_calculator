import pytest
from pnl_calculator.pnl import PnL

def test_fifo_example():
    trades = [
        (101, "TFS", "B", 11.00, 15),
        (102, "TFS", "B", 12.50, 15),
        (103, "TFS", "S", 13.00, 20),
        (104, "TFS", "S", 12.75, 10),
    ]

    calc = PnL("fifo")
    results = calc.process_trades(trades)

    assert results == [
        (103, "TFS", 32.50),
        (104, "TFS", 2.50),
    ]


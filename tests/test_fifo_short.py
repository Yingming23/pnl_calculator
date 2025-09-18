from pnl_calculator.pnl import PnL

def test_short_fifo():

    trades = [
        (101, "TFS", "S", 10.0, 5),
        (102, "TFS", "S", 12.0, 7),
        (103, "TFS", "B", 11.0, 8),
        (104, "TFS", "B",  9.0, 4),
    ]

    calc = PnL("fifo")
    results = calc.process_trades(trades)

    assert results == [
        (103, "TFS", -2.00),
        (104, "TFS", 12.00),
    ]
import MetaTrader5 as mt5

MT5_PATH = r"C:\Program Files\Pepperstone MetaTrader 5\terminal64.exe"

symbol = "XAUUSD"
lot = 0.01

if not mt5.initialize(path=MT5_PATH):
    print("initialize failed:", mt5.last_error())
    quit()

account = mt5.account_info()
print("Hesap:", account.login)

symbol_info = mt5.symbol_info(symbol)

if symbol_info is None:
    print("Symbol bulunamadı")
    mt5.shutdown()
    quit()

if not symbol_info.visible:
    mt5.symbol_select(symbol, True)

tick = mt5.symbol_info_tick(symbol)

price = tick.ask

sl = price * 0.99
tp = price * 1.01

request = {
    "action": mt5.TRADE_ACTION_DEAL,
    "symbol": symbol,
    "volume": lot,
    "type": mt5.ORDER_TYPE_BUY,
    "price": price,
    "sl": sl,
    "tp": tp,
    "deviation": 20,
    "magic": 123456,
    "comment": "test bot",
    "type_time": mt5.ORDER_TIME_GTC,
    "type_filling": mt5.ORDER_FILLING_IOC,
}

result = mt5.order_send(request)

print("RESULT:", result)

mt5.shutdown()
import MetaTrader5 as mt5

MT5_PATH = r"C:\Program Files\Pepperstone MetaTrader 5\terminal64.exe"

if not mt5.initialize(path=MT5_PATH):
    print("initialize failed:", mt5.last_error())
    quit()

print("MT5 bağlandı")

account_info = mt5.account_info()
print("Hesap:", account_info)

symbol = "XAUUSD"

symbol_info = mt5.symbol_info(symbol)

if symbol_info is None:
    print("Symbol bulunamadı:", symbol)
else:
    print("Symbol OK")

tick = mt5.symbol_info_tick(symbol)
print("Tick:", tick)

mt5.shutdown()
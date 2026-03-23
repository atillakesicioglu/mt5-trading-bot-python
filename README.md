# MT5 (Pepperstone) — Python bağlantı ve test scriptleri

MetaTrader 5 terminali ile Python `MetaTrader5` paketi üzerinden bağlantı ve sembol/tick kontrolü; ayrıca **demo/test** amaçlı market emri örneği.

## Gereksinimler

- Windows, kurulu **MetaTrader 5** (ör. Pepperstone MT5)
- Python 3.10+ önerilir

## Kurulum

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

`connection_test.py` içindeki `MT5_PATH` değerini kendi `terminal64.exe` yolunuza göre güncelleyin.

## Çalıştırma

```bash
python connection_test.py
```

Emir gönderen test (gerçek/demo hesapta işlem açabilir):

```bash
python order_test.py
```

## Uyarı

`order_test.py` **alım emri** gönderir. Yalnızca anladığınız ve riskini kabul ettiğiniz ortamda çalıştırın. Bu depo yatırım tavsiyesi değildir.

## Portfolyo notu

MT5 Python API ile bağlantı, sembol bilgisi ve `order_send` akışının minimal örnekleri; ticari strateji veya tam bot değildir.

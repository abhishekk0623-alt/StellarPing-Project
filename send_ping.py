import requests, time
from stellar_sdk import Keypair, Server, TransactionBuilder, Network
from stellar_sdk import Asset
asset=Asset.native()

SECRET_KEY = "SAHQJFPC7RUUFKAD5QVM7JXUK5GFM2A4SVGF3L4JHCVMV2U63G2VBYJK"  # replace with your SECRET from step 4
HORIZON_URL = "https://horizon-testnet.stellar.org"
PING_URL = "https://www.google.com"    # website to check
BASE_FEE = 100

server = Server(horizon_url=HORIZON_URL)
kp = Keypair.from_secret(SECRET_KEY)
PUBLIC_KEY = kp.public_key

def is_online(url=PING_URL, timeout=3):
    try:
        r = requests.get(url, timeout=timeout)
        return r.status_code == 200
    except Exception:
        return False

def short_ts():
    return time.strftime("%Y%m%d%H%M", time.gmtime())

def build_memo(status):
    ts = short_ts()
    memo = f"P:{ts}:{status}"
    return memo[:28]

def submit_memo(memo_text):
    acct = server.load_account(PUBLIC_KEY)
    tx = (
        TransactionBuilder(
            source_account=acct,
            network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
            base_fee=BASE_FEE,
        )
        .add_text_memo(memo_text)
        .append_payment_op(destination=PUBLIC_KEY, amount="0.00001", asset=asset)
        .build()
    )
    tx.sign(kp)
    resp = server.submit_transaction(tx)
    return resp

if __name__ == "__main__":
    status = "OK" if is_online() else "FAIL"
    memo = build_memo(status)
    print("Sending memo:", memo)
    try:
        resp = submit_memo(memo)
        print("Submitted! Transaction Hash:", resp["hash"])
    except Exception as e:
        print("Error:", e)

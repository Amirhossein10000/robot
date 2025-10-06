from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json
from token_and_API_key import URL, KEY

def get_crypto_data():
    url = URL
    parameters = {
    'start':'1',
    'limit':'5000',
    'convert':'USD'
    }
    headers = {
    'Accepts': 'application/json',
    'X-CMC_PRO_API_KEY': KEY,
    }

    session = Session()
    session.headers.update(headers)

    try:
        response = session.get(url, params=parameters)
        data = json.loads(response.text)
        data_coin = []
        for coin in data['data'][:10]:
                name = coin['name']
                symbol = coin['symbol']
                price = coin['quote']['USD']['price']
                data_coin.append(f"{name} ({symbol}): ${price:.2f}")
        return data_coin
    except (ConnectionError, Timeout, TooManyRedirects) as e:
        print(e)
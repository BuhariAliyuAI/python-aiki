import json
import urllib.request

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
bayani = json.loads(urllib.request.urlopen(url).read())

print("Farashin Bitcoin (USD):", bayani["bitcoin"]["usd"])

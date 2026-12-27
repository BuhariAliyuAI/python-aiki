import json
import urllib.request

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
bayani = json.loads(urllib.request.urlopen(url).read())
farashi = bayani["bitcoin"]["usd"]

print("Farashin Bitcoin:", farashi)

if farashi > 50000:
    print("FADAKARWA: Bitcoin ya haura 50000!")
else:
    print("Bitcoin yana kasa da 50000.")

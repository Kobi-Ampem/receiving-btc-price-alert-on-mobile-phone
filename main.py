from vonage import Vonage, Auth
from vonage_sms import SmsMessage
import requests


auth = Auth(api_key='your_api_key', api_secret='your_api_secret')
client = Vonage(auth=auth)



def inform_AfiaBTC(price):
    message = SmsMessage(
        from_="Vonage APIs",
        to="put_your_number_here",
        text= f"Hello there, the bitcoin is good and it is: {price}"
)
    response = client.sms.send(message)
    if response.messages[0].status == "0":
        print("Message sent successfully.")
    else:
        print(f"Message failed with error: {response.messages[0].error_text}")

my_good_price = 110090.085
response = requests.get("https://api.coinbase.com/v2/prices/buy?currency=USD")
price = float(response.json()['data']['amount'])
if (price < my_good_price):
    inform_AfiaBTC(price)
print(price)



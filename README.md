# receiving-btc-price-alert-on-mobile-phone

Receive real-time Bitcoin (BTC) price alerts directly on your mobile phone using the [Vonage SMS API]


##  Project Overview

This Python project monitors the price of Bitcoin and sends an SMS alert to your mobile phone when the price reaches a specified threshold. It uses the **Vonage API** for sending messages.


##  Features

-  Real-time BTC price checking via API
-  Sends SMS alerts using Vonage
-  Customizable price threshold
-  Clean and simple Python code
-  Virtual environment support (`bs_env`)


## Technologies Used

- Python 3
- Vonage SMS API
- `requests` library
- Virtual environment (`venv`)


##  Setup Instructions

1. Clone the Repository
2. Create and Activate Virtual Environment
3. Install Dependencies using pip install -r requirements.txt
4. Set Up Environment Variables
5. Run the script

### Sample output when price is below threshold and SMS sends successfully
Message sent successfully.
Current BTC price: 109500.23

### Sample output when price is above threshold (no SMS sent)
Current BTC price: 111200.45



### License
This project is licensed under the MIT License.

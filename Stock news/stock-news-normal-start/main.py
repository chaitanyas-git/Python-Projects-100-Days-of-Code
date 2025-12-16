import requests
import json
import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv
load_dotenv()
#smtp
my_email = os.environ.get("MY_EMAIL_ID")
my_password = os.environ.get("MY_PASSWORD")
to_email = os.environ.get("TO_EMAIL")

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
stock_api_key = os.environ.get("STOCK_API_KEY")
news_api_key = os.environ.get("NEWS_API_KEY")
stock_parameters = {
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK_NAME,
    "apikey": stock_api_key
}

news_params = {
    "apiKey": news_api_key,
    "qInTitle": COMPANY_NAME
}
    ## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

#the api has restriction of 25 requests per day hence downloaded the data and performed

# stock_response = requests.get(STOCK_ENDPOINT, params=stock_parameters)
# stock_response.raise_for_status()
with open("stock_json.json") as file:
    stock_json = json.load(file)
    stock_data = stock_json["Time Series (Daily)"]

#TODO 1. - Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]
# yesterday_stock = [stock_data.yest_price for (stock_data.close, stock_data.yest_price) in stock_data.items()]
stock_list = [value for (key, value) in stock_data.items()]
yesterday_stock = float(stock_list[0]["4. close"])
print(yesterday_stock)


#TODO 2. - Get the day before yesterday's closing stock price
DBY_stock = float(stock_list[1]["4. close"])
print(DBY_stock)
#TODO 3. - Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp
Difference = yesterday_stock - DBY_stock
print(Difference)
up_down = None
if Difference > 0:
    up_down = "🔺"
else:
    up_down = "🔻"
#TODO 4. - Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.
percentage_diff = (abs(Difference)/yesterday_stock)*100
percentage_diff = round(percentage_diff, 2)
print(f"{percentage_diff}%")
#TODO 5. - If TODO4 percentage is greater than 5 then print("Get News").
if percentage_diff > 1:
    # TODO 6. - Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.
    news_response = requests.get(url=NEWS_ENDPOINT, params=news_params)
    news_response.raise_for_status()
    news_data = news_response.json()
    articles = news_data["articles"]
    # print(articles)
    ## STEP 2: https://newsapi.org/ 
    # Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 
    #TODO 7. - Use Python slice operator to create a list that contains the first 3 articles. Hint: https://stackoverflow.com/questions/509211/understanding-slice-notation
    three_articles = articles[:3]
    #TODO 8. - Create a new list of the first 3 article's headline and description using list comprehension.
    formatted_articles = [f"{STOCK_NAME}: {up_down}{percentage_diff}% \n\nHeadline: {article['title']}. \n\nBreif: {article['description']}" for article in three_articles]
    print(formatted_articles)
    ## STEP 3: Use twilio.com/docs/sms/quickstart/python
    #to send a separate message with each article's title and description to your phone number. 
    #TODO 9. - Send each article as a separate message via Twilio.
    #twilio not working, hence smtp/gmail
    #emailMessage:

    for article in formatted_articles:
        with smtplib.SMTP("smtp.gmail.com") as connection:
            msg = EmailMessage()
            msg.set_content(f"{article}")
            msg["Subject"] = f"{STOCK_NAME}: {up_down}{percentage_diff}%"
            msg["From"] = my_email
            msg["To"] = to_email
            connection.starttls()
            connection.login(user=my_email, password= my_password)
            connection.send_message(msg)



#Optional TODO: Format the message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""


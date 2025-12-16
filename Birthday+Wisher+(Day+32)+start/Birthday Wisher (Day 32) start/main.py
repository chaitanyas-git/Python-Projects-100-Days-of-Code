import smtplib
import random
import datetime as dt
import os
from dotenv import load_dotenv
load_dotenv()

my_email = os.environ.get("MY_EMAIL_ID")
password = os.environ.get("MY_PASSWORD")
to_email = os.environ.get("TO_EMAIL_ID")

now = dt.datetime.now()
weekday = now.weekday()
if weekday == 1:
    with open("quotes.txt") as quotes_file:
        all_quotes = quotes_file.readlines()
        quote = random.choice(all_quotes)

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email, to_addrs=to_email, msg=f"Subject: Monday Motivation \n\n {quote}")

# now = dt.datetime.now()
# weekday = now.weekday()
# connection = smtplib.SMTP("smtp.gmail.com")
# connection.starttls()
# connection.login(user=my_email, password=password)
# connection.sendmail(from_addr=my_email, to_addrs=to_email, msg="Subject:Hello\n\nHello, this is the body of the email.")
# connection.close()

# with smtplib.SMTP("smtp.gmail.com") as connection:
#     connection.starttls()
#     connection.login(user=my_email, password=password)
#     connection.sendmail(from_addr=my_email, to_addrs=to_email,
#                         msg="Subject:Hello\n\nHello, this is the body of the email.")
#
# import datetime as dt
#
# now = dt.datetime.now()
# year = now.year
# month = now.month
# day_of_week = now.weekday()
# print(day_of_week)
#
# D_O_B = dt.datetime(year=2199, month=11, day=31, hour=9)
# print(D_O_B)

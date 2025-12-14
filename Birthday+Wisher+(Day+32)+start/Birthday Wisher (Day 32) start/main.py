import smtplib
import random
import datetime as dt

my_email = "csv821@gmail.com"
password = "gvxe qhsu dreu pgrp"

now = dt.datetime.now()
weekday = now.weekday()
if weekday == 1:
    with open("quotes.txt") as quotes_file:
        all_quotes = quotes_file.readlines()
        quote = random.choice(all_quotes)

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email, to_addrs="csv821@yahoo.com", msg=f"Subject: Monday Motivation \n\n {quote}")

# now = dt.datetime.now()
# weekday = now.weekday()
# connection = smtplib.SMTP("smtp.gmail.com")
# connection.starttls()
# connection.login(user=my_email, password=password)
# connection.sendmail(from_addr=my_email, to_addrs="csv821@yahoo.com", msg="Subject:Hello\n\nHello, this is the body of the email.")
# connection.close()

# with smtplib.SMTP("smtp.gmail.com") as connection:
#     connection.starttls()
#     connection.login(user=my_email, password=password)
#     connection.sendmail(from_addr=my_email, to_addrs="csv821@yahoo.com",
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
# D_O_B = dt.datetime(year=2003, month=5, day=21, hour=9)
# print(D_O_B)

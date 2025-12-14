##################### Extra Hard Starting Project ######################
import datetime as dt
import pandas as pd
import random
import smtplib
#smtp
myemail = "csv821@gmail.com"
password = "gvxe qhsu dreu pgrp"
# 1. Update the birthdays.csv
now = dt.datetime.now()
today_month = now.month
today_day = now.day
today = (today_month, today_day)

# 2. Check if today matches a birthday in the birthdays.csv
data = pd.read_csv("birthdays.csv")
birthdays_dict = {(data_row["month"], data_row["day"]):data_row for (index, data_row) in data.iterrows()}

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
if today in birthdays_dict :
    birthday_person = birthdays_dict[today]
    file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
    with open(file_path) as letter_file:
        content = letter_file.read()
        updated_content = content.replace("[NAME]", birthday_person["name"])

        # 4. Send the letter generated in step 3 to that person's email address.
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=myemail, password=password)
            connection.sendmail(from_addr=myemail, to_addrs=birthday_person["email"],
                                msg=f"Subject: Happy Birthday !!\n\n{updated_content}")





import requests
from bs4 import BeautifulSoup
import smtplib
import os
from dotenv import load_dotenv
load_dotenv()

my_email = os.environ.get("MY_EMAIL_ID")
my_password = os.environ.get("MY_PASSWORD")
smtp_address = os.environ.get("SMTP_ADDRESS")


webpage_url = "https://appbrewery.github.io/instant_pot/"
live_url = "https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6"
header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36",
    "Accept-Language": "en-IN,en-GB;q=0.9,en-US;q=0.8,en;q=0.7",
}

response = requests.get(url=live_url, headers=header)
webpage = response.text
print(webpage)

soup = BeautifulSoup(webpage, "html.parser")
price = float(soup.find("span",class_="aok-offscreen").getText().split("$")[1])
product_name = soup.find("span", id="productTitle").getText()


if price <100:
    message = f"{product_name} is on sale for {price}"
    with smtplib.SMTP(smtp_address) as connection:
        # print("success")
        connection.starttls()
        connection.login(user=my_email, password=my_password)
        connection.sendmail(from_addr=my_email, to_addrs="csv821@yahoo.com",
                            msg=f"Subject: Lower Price detected on Amazon \n\n"
                                f"Lower price detected for {product_name}.\n"
                                f"{message}\n"
                                f"{webpage_url}".encode("utf-8"))
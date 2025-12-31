import requests
from bs4 import BeautifulSoup
import smtplib
import os
from dotenv import load_dotenv


load_dotenv()


_my_email = os.environ["MY_EMAIL"]
_user_email = os.environ["USER_EMAIL"]
_my_password = os.environ["PASSWORD"]


url = requests.get("https://appbrewery.github.io/instant_pot/")
soup = BeautifulSoup(url.content, 'html.parser')

dollar_str = soup.find("span", class_="a-price-whole").getText()
cents_str = soup.find("span", class_="a-price-fraction").getText()
price_str = dollar_str + cents_str
price = float(price_str)


raw_title = soup.find(name="span", class_="a-size-large product-title-word-break", id="productTitle").get_text()
cleaned_title = ' '.join(raw_title.split())


if price < 100:

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()  # make connection secure
        connection.login(user=_my_email, password=_my_password)
        connection.sendmail(
            from_addr=_my_email,
            to_addrs=_user_email,
            msg=f"Subject: Amazon Price Alert!\n\n{cleaned_title} is now ${price}".encode("utf-8")
        )

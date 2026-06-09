from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv

####----  Add these to a .env file ----####
# SMTP_ADDRESS="smtp.gmail.com"
# EMAIL_ADDRESS="your_email_address_here"
# EMAIL_PASSWORD="email_app_password_here"


load_dotenv()

#practice_url = 'https://appbrewery.github.io/instant_pot/'

url = 'https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6'

response = requests.get(url, headers={"Accept-Language":"en-US"})

soup = BeautifulSoup(response.content, 'html.parser')
print(soup.prettify())

price = soup.find(class_='a-offscreen').get_text()

price_without_currency = price.split('$')[1]

price_with_decimal = float(price_without_currency)
print(price_with_decimal)

#Send the email

title = soup.find(id='productTitle').get_text().strip()
print(title)

BUY_PRICE = 100

if price_with_decimal < BUY_PRICE:
    message=f'{title} is on sale for ${price_with_decimal}'
    with smtplib.SMTP(os.environ['SMTP_ADDRESS'], 587) as connection:
        connection.starttls()
        result = connection.login(os.environ['EMAIL_ADDRESS'], os.environ['EMAIL_PASSWORD'])
        connection.sendmail(
            from_addr=os.environ['EMAIL_ADDRESS'],
            to_addrs=os.environ['EMAIL_ADDRESS'],
            msg=f"Subject: Amazon Price Alert!\n\n{message}\n{url}".encode("utf-8")
        )

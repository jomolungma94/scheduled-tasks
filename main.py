import os
import requests
import smtplib

OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"
api_key = os.environ["OWM_API_KEY"]
my_email = os.environ["MY_EMAIL"]
password = os.environ["MY_PASSWORD"]
to_email = os.environ["TO_EMAIL"]

weather_params = {
    "lat": 48.4393,  # Мукачево
    "lon": 22.7178,
    "appid": api_key,
    "units": "metric",  # градуси Цельсія
    "lang": "ua",  # опис українською
    "cnt": 4,  # 4 прогнози по 3 години = 12 годин
}

response = requests.get(OWM_ENDPOINT, params=weather_params)
response.raise_for_status()
weather_data = response.json()

will_rainy = False
for forecast in weather_data["list"]:
    weather_id = forecast["weather"][0]["id"]
    if weather_id < 700:
        will_rainy = True

if will_rainy:
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=to_email,
            msg="Subject: Weather!\n\nTODAY IS RAINY",
        )
    print("Rain expected, email sent")
else:
    print("No rain")
import datetime
import requests
import os


class WeatherForecast:
    def __init__(self, filename="weather.txt"):
        self.filename = filename
        self.cache = {}


        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                for line in f:
                    date, weather = line.strip().split("|")
                    self.cache[date] = weather


    def __setitem__(self, date, weather):
        self.cache[date] = weather

        with open(self.filename, "a") as f:
            f.write(f"{date}|{weather}\n")


    def __getitem__(self, date):
        return self.cache.get(date)


    def __iter__(self):
        return iter(self.cache.keys())


    def items(self):
        for date, weather in self.cache.items():
            yield date, weather


    def fetch_weather(self, date):
        latitude = 51.5074
        longitude = -0.1278

        url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
            f"&daily=precipitation_sum"
            f"&timezone=Europe%2FLondon"
            f"&start_date={date}"
            f"&end_date={date}"
        )

        try:
            response = requests.get(url)
            data = response.json()
            precipitation = data["daily"]["precipitation_sum"][0]
        except:
            precipitation = None

        if precipitation is None or precipitation < 0:
            return "I don't know"
        elif precipitation == 0.0:
            return "It will not rain"
        else:
            return f"It will rain ({precipitation} mm)"



weather_forecast = WeatherForecast()

user_date = input("Enter a date (YYYY-mm-dd): ")

if user_date == "":
    searched_date = (
        datetime.date.today() +
        datetime.timedelta(days=1)
    ).strftime("%Y-%m-%d")
else:
    try:
        searched_date = datetime.datetime.strptime(
            user_date,
            "%Y-%m-%d"
        ).strftime("%Y-%m-%d")
    except ValueError:
        print("Wrong date format! Use YYYY-mm-dd.")
        exit()


if weather_forecast[searched_date]:
    print(weather_forecast[searched_date])
    exit()


result = weather_forecast.fetch_weather(searched_date)

print(result)

weather_forecast[searched_date] = result
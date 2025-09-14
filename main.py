import requests
from datetime import datetime

api_key = 'ed75e7d918ae6b7f8e6d78cb48beeb47'

user_input = input("Hava durumunu öğrenmek istediğiniz şehri girin: ")

forecast_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/forecast?q={user_input}&units=metric&APPID={api_key}"
).json()

if forecast_data['cod'] == '404':
    print("Şehir bulunamadı")
else:
    print(f"\n{user_input} için 5 Günlük Hava Tahmini:\n")

    for forecast in forecast_data['list']:
        dt_txt = forecast['dt_txt']
        # sadece saat 12:00 olan tahminleri alıyoruz (gün ortası)
        if "12:00:00" in dt_txt:
            date = datetime.strptime(dt_txt, "%Y-%m-%d %H:%M:%S").strftime("%d %B %Y")
            temp = round(forecast['main']['temp'])
            weather = forecast['weather'][0]['description']
            print(f"{date} -> {weather.capitalize()}, {temp}ºC")



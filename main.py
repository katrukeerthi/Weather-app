import requests

api_key ="a79a22d331caa7f1f0f02e4a23c761ef"
print(len(api_key))
city = input("enter your city name:")
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
response = requests.get(url)
if response.status_code == 200:

    # Step 6: Convert JSON to Python dictionary
    data = response.json()

    # Step 7: Extract required information
    city_name = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]
     # Step 8: Display Weather Information
    print("\n------ Weather Report ------")
    print("City:", city_name)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
    print("Weather:", weather)
    print("Wind Speed:", wind_speed, "m/s")

else:
    print("Error:", response.status_code)
    print(response.json()["message"])


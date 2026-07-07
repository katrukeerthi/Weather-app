# 🌦️ Python Weather App

A simple Python application that fetches real-time weather information using the OpenWeatherMap API. The application allows users to enter a city name and displays the current temperature, humidity, weather condition, and wind speed.

## 📌 Features

- Get real-time weather information
- Search weather by city name
- Display temperature in Celsius
- Display humidity
- Display weather description
- Display wind speed
- Handle invalid city names and API errors

## 🛠️ Technologies Used

- Python 3
- Requests Library
- OpenWeatherMap API
- JSON Parsing

## 📂 Project Structure

```
Python-Weather-App/
│── weather.py
│── README.md
│── requirements.txt
```

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Python-Weather-App.git
```

2. Navigate to the project folder:

```bash
cd Python-Weather-App
```

3. Install the required package:

```bash
pip install requests
```

## ▶️ Usage

1. Get your free API key from OpenWeatherMap.
2. Open `weather.py`.
3. Replace:

```python
api_key = "YOUR_API_KEY"
```

with your own API key.

4. Run the program:

```bash
python weather.py
```

5. Enter a city name when prompted.

Example:

```
Enter your city name: Hyderabad
```

## 📸 Sample Output

```
------ Weather Report ------
City: Hyderabad
Temperature: 31.2 °C
Humidity: 58 %
Weather: clear sky
Wind Speed: 4.5 m/s
```

## 📚 Concepts Used

- REST API
- HTTP GET Request
- JSON Parsing
- Python Dictionaries
- Error Handling
- User Input

## 🚀 Future Enhancements

- Weather icons
- 5-day weather forecast
- GUI using Tkinter
- Search history
- Current location weather

## 👨‍💻 Author

Developed as a Python mini project for learning APIs and JSON Parsing.

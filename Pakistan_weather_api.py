import requests
import json
import pandas as pd
# take city name from user
city_names = ['parachinar', 'peshawar', 'islamabad', 'lahore', 'quetta', 'karachi', 'faisalabad']
for city in city_names:
    # Api key
    api_key = '29a5461f83200ecc9d2409fd81c44960'
    api_url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
    # Server response
    response = requests.get(api_url)
    # Data fetched from server
    server_data = response.json()
    data = json.dumps(server_data, indent=4)
    # Data point we will get from open weather website
    City_name = f"{city}"
    Id = server_data['weather'][0]['id']
    Description = server_data['weather'][0]['description']
    Temp = server_data['main']['temp']
    Pressure = server_data['main']['pressure']
    Humidity = server_data['main']['humidity']
    Sea_level = server_data['main']['sea_level']
    # Creating a python dictionary for storing data
    dict_data = {"City Name": City_name, "ID": Id, "Description": Description, "Temperature": Temp, "Pressure": Pressure, "Humidity": Humidity, "Sea Level": Sea_level}
    # printing the scraped dict_data
    print(dict_data)
    # Convert to Dataframe
    df = pd.DataFrame([dict_data])
    # Save to csv
    df.to_csv("WeatherDataOfParachinar.csv", index=False)
    print("Saved to csv successfully")
    print("**********************************************************************************")

























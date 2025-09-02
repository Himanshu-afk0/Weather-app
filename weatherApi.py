import requests
api_key ="1Imc4pIBV0CVmbHuQdshGdTvvKDWN1s3" #with your own api key
city = input("Enter your city :")
url = f"http://dataservice.accuweather.com/locations/v1/cities/search?q={city}&apikey={api_key}"

def fetchLocationKey():
    location_url = url
    response = requests.get(location_url)
    data = response.json()
    if response.status_code == 200 and data:
        location_key = data[0] ['Key']
        return location_key
    else:
        print("Error fetching location key")
        
location_Key = fetchLocationKey()

weather_url =f"http://dataservice.accuweather.com/currentconditions/v1/{location_Key}?apikey={api_key}"
response= requests.get(weather_url)

if response.status_code == 200 :
    weather_data = response.json()
    if weather_data:
        temperature = weather_data[0]['Temperature'] ['Metric']['Value']
        unit = weather_data[0]['Temperature'] ['Metric']
        description = weather_data[0]['WeatherText']
        print(f"Curremt weather in (city) is {description}, {temperature} degree {unit}")
    else:
        print(f"No weather data found")
else:
    print(f"Failed to fetch weather. Status: {response.status_code}")
        
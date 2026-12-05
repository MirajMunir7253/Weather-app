import requests
from config import API_KEY, BASE_URL

def get_weather(city):

    #API REQUESTS PARAMETERS
    params = {
        "q" : city,
        "appid" : API_KEY,
        "units" : "metric"
    }

    try:
        #send get requests to the weather API
        response = requests.get(
            BASE_URL,
            params  = params,
            timeout=10
        )

        #CHECK FOR HTTP ERRORS
        response.raise_for_status()

        #convert JSON response into a python dictionary
        data = response.json()

        #EXTRACT REQUIRED WEATHER INFORMATION
        weather = {
            "city" : data["name"],
            "country" : data["sys"]["country"],
            "temperature": round(data["main"]["temp"]),
            "humidity": data["main"]["humidity"],
            "wind" : data["wind"]["speed"],
            "description" : data["weather"][0]["description"]
        }

        return weather

    #HANDLE HTTP ERRORS
    except requests.exceptions.HTTPError :
        if response.status_code == 404:
            print("Error: City not found.")

        elif response.status_code ==401:
            print ("Error: Invalid API key.")

        else: 
            print("Error: Unable to retrieve weather data.")

            #HANDLE CONNECTION AND TIMEOUT ERRORS
    except requests.exceptions.RequestException: 
        print ("Error: Please check your internet connection.")


        #HANDLE JSON MISSING DATA ERRORS
    except (KeyError, ValueError):
        print ("Error: Invalid weather data recieved.")

        return None
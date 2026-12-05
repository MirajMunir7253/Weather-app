import weather 

print ("====== WEATHER APPLICATION =======")
city = input("Enter your city name: ")
weather = weather.get_weather(city)

if weather:
    print("\n==== CURRENT WEATHER ====")
    print("City:", weather["city"])
    print("country:", weather["country"])
    print("temperature:", weather["temperature"])
    print("Weather:", weather["description"])
    print("Humidity:", weather["humidity"], "%")
    print("Wind Speed:", weather["wind"], "m/s")
else:
    print("Unable to display weather information.")

   
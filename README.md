# test_geoapi
Repository created specifically for testing of GeoIP API task.

# Inventory and contents of the directories
 - python_script directory: test_script2.py (Used to get GeoIP info via Terminal)
 - geoip_web directory: app.py (Python script used for Flask Web App), Dockerfile (Instructions for Docker on how to build the app), templates/index.html (HTML form for user input)

# Tools
 - Visual Studio Code: Used to create files and make changes for .py files, can be used to run test of the script as well.
 - Docker: Installed to create Containers for web app and to run the Container.
 - Terminal
 - Different YT and Online guides to get familiar with Python scripts and Docker.

# Summary of the task
 Task: Creating a simple Python script to fetch current IP geoip information from URL (http://www.geoplugin.net/json.gp?ip={ip_address}) API and print with all geoip info which is available via API. Has to loop every 60 seconds.

 - Created a test_script2.py
 - Installed "requests" library to make HTTP requests.
 - Importing two libraries: requests and time. requests lib. will be used for HTTP requests, time will allow us to pause the script for a specific amount of time.
 - Defined a function fetch_geoip_info with optional parameter ip_address. Since it is "empty", API will return info of your current public IP.
 - Using url f-string formatting to add IP address to the URL
 - Creaing a API request:
    - requests.get(url) # Sends a GET req. to the API
    - raise_for_status() # Shows an error if the request failed (404 or 500)
    - response.json() # Converts the JSON response into Python dictionary
 - Print the GeoIP info:
    - print("GeoIP Info:" # Loops through each key-value pair in dictionary and prints it
    - print ("_" * 40) # Prints a line of dashes to separate each output block visually
 - Errors:
    - except requests.RequestException as e:
          print(f"Error fetching GeoIP info: {e}") # Catches any errors that happen during the request and prints a error                                                     message that can indicate what is the cause of the error
 - Main Loop:
    - def main():
          while True: # Creates an Infinite loop
              fetch_geoip_info() # Calls the function to get and print the data
              time.sleep(60) # pauses the script for 60 seconds before repeating
 - Entry Point:
     if __name__ == "__main__": # Ensures the script runs only when executed directly.
         main()  # Calls the main() function to start the loop

- Started the script with command: python3 test_script2.py
- Output ex.:

  GeoIP Info:
geoplugin_request: 109.245.206.145
geoplugin_status: 200
geoplugin_delay: 1ms
geoplugin_credit: Some of the returned data includes GeoLite2 data created by MaxMind, available from <a href='https://www.maxmind.com'>https://www.maxmind.com</a>.
geoplugin_city: Belgrade
geoplugin_region: Belgrade
geoplugin_regionCode: 00
geoplugin_regionName: Belgrade
geoplugin_areaCode: 
geoplugin_dmaCode: 
geoplugin_countryCode: RS
geoplugin_countryName: Serbia
geoplugin_inEU: 0
geoplugin_euVATrate: False
geoplugin_continentCode: EU
geoplugin_continentName: Europe
geoplugin_latitude: 44.8046
geoplugin_longitude: 20.4637
geoplugin_locationAccuracyRadius: 50
geoplugin_timezone: Europe/Belgrade
geoplugin_currencyCode: RSD
geoplugin_currencySymbol: None
geoplugin_currencySymbol_UTF8: 
geoplugin_currencyConverter: 107.262
----------------------------------------

Docker image web app

 - Created directory to have the following
   - app.py # Flask web app script
   - templates/index.html # Simple HTML form
   - Dockerfile # Docker instructions
- Built the image with command docker build -t geoip-web .
- Run container with command docker run -d -p 8080:8080 geoip-web
- Opened a browser and went to http://localhost:8080

# End file
    

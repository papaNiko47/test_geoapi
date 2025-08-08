import requests
import time
 
def fetch_geoip_info(ip_address=""):
    url = f"http://www.geoplugin.net/json.gp?ip={ip_address}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        geoip_data = response.json()
        print("GeoIP Info:")
        for key, value in geoip_data.items():
            print(f"{key}: {value}")
        print("-" * 40)
    except requests.RequestException as e:
        print(f"Error fetching GeoIP info: {e}")
 
def main():
    while True:
        fetch_geoip_info()  # Empty IP fetches info for current public IP
        time.sleep(60)      # Wait for 1 minute
 
if __name__ == "__main__":
    main()

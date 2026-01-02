import requests

def is_internet_available():
    try:
        requests.get("https://www.google.com", timeout=3)
        return True
    except requests.RequestException:
        return False
    
    
def get_location():
    data = requests.get("https://ipinfo.io/json").json()
    return data["city"]
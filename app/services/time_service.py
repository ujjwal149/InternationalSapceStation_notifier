import requests
from datetime import datetime

def is_night(lat:float,lng:float):
    params={
        "lat":lat,
        "lng":lng,
        "formate":0
    }
    response = requests.get("https://api.sunrise-sunset.org/json",params=parms,timeout=5)
    response.raise_for_status
    data = response.json()
    
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    
    time_now = datetime.utcnow().hour
    
    return time_now >= sunset or time_now <= sunrise
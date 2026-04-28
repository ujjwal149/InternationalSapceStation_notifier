import requests

def is_iss_overhead(lat:float,lng:float):
    response = requests.get("http://api.open-notify.org/iss-now.json", timeout=5)
    response.raise_for_status()
    data = response.json()
    
    iss_lat = float(data["iss_position"]["latitude"])
    iss_lng = float(data["iss_position"]["longitude"])
    
    return(
        lat-5 <= iss_lat <= lat+5 and lng-5 <= iss_lng <= lng+5
    )
    
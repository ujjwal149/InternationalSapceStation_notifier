from fastapi import APIRouter
from app.services.iss_service import is_iss_overhead
from app.services.time_service import is_night

router = APIRouter()

@router.get("/")
def home():
    return {"message":"ISS Notifier API is working"}

@router.get("/iss_status")
def get_iss_status(lat:float=13.60,lng:float=116.8):
    overhead = is_iss_overhead(lat,lng)
    night = is_night(lat,lng)
    
    return{
        "is_overhead": overhead,
        "is_night": night,
        "should_notify": overhead and night
    }
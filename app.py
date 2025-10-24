from fastapi import FastAPI
from pydantic import BaseModel
from flight import run_flight_task

app = FastAPI()

class FlightRequest(BaseModel):
    from_city: str
    to_city: str
    departure_date: str
    return_date: str = ""
    travelers: int
    travel_class: str
    trip_type: str

@app.post("/search_flights")
def search_flights(request: FlightRequest):
    try:
        run_flight_task(
            from_city=request.from_city,
            to_city=request.to_city,
            departure_date=request.departure_date,
            return_date=request.return_date,
            travelers=request.travelers,
            travel_class=request.travel_class,
            trip_type=request.trip_type
        )
        return {"status": "success", "message": "Flight agent started!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

from browser_use import Agent, ChatGoogle
from dotenv import load_dotenv
import os

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_GEMINI_API_KEY")
GOIBIBO_MOBILE = os.getenv("GOIBIBO_MOBILE")

# Function to get traveller details from .env
def get_traveller_details(index):
    return {
        "name": os.getenv(f"TRAVELLER{index}_NAME"),
        "lastname": os.getenv(f"TRAVELLER{index}_LASTNAME"),
        "gender": os.getenv(f"TRAVELLER{index}_GENDER"),
        "nationality": os.getenv(f"TRAVELLER{index}_NATIONALITY"),
        "dob_day": os.getenv(f"TRAVELLER{index}_DOB_DAY"),
        "dob_month": os.getenv(f"TRAVELLER{index}_DOB_MONTH"),
        "dob_year": os.getenv(f"TRAVELLER{index}_DOB_YEAR"),
        "email": os.getenv(f"TRAVELLER{index}_EMAIL") if index == 1 else None
    }

def run_flight_task(from_city, to_city, departure_date, return_date, travelers, travel_class, trip_type):
    """
    Flight automation task in manager-style (soft-coded step/action pattern)
    """

    # Build traveller details dynamically, each traveller in its own box
    traveller_text = ""
    for i in range(1, travelers + 1):
        t = get_traveller_details(i)
        if i == 1:
            traveller_text += f"""
- Fill Traveller 1 Box:
  - First/Middle Name: {t['name']}
  - Last Name: {t['lastname']}
  - Gender: {t['gender']}
  - Nationality if dropdown appears: {t['nationality']}
  - DOB Day/Month/Year if fields appear: {t['dob_day']}/{t['dob_month']}/{t['dob_year']}
  - Mobile: {GOIBIBO_MOBILE} (only for Traveller 1)
"""
        else:
            traveller_text += f"""
- Click "+ Add New Details" to open Traveller {i} box
- Fill Traveller {i} Box:
  - First/Middle Name: {t['name']}
  - Last Name: {t['lastname']}
  - Gender: {t['gender']}
  - Nationality if dropdown appears: {t['nationality']}
  - DOB Day/Month/Year if fields appear: {t['dob_day']}/{t['dob_month']}/{t['dob_year']}
"""

    task = f"""
STEP 1: Open Goibibo flight search
- ACTION 1: Open new tab: https://www.google.com
- ACTION 2: Type search: "flight from {from_city} to {to_city}" and click search
- ACTION 3: Scroll down to "Show Flights" button, click it (if agent lands on wrong URL)

STEP 2: Set Trip Preferences from Streamlit
- Click Trip Type dropdown → Select: {trip_type}
- Click Travellers dropdown → Set number: {travelers}
- Click Class dropdown → Select: {travel_class}
- Set Departure Date: {departure_date}
- IF Round Trip → Set Return Date: {return_date}

STEP 3: Select flight
- Click "Cheapest" button
- LOOP: Check each flight in cheapest list
    - IF "Book with Goibibo" available → Click "Continue" and BREAK
    - ELSE → Go back and try next flight, close popup if any

STEP 4: Traveller login and details
- Scroll to "Traveller Details"
- Click "Login"
- Enter mobile number: {GOIBIBO_MOBILE}
- Enter OTP via SMS, fallback to WhatsApp if invalid
- Close any popups, handle city popup, Trip Secure
{traveller_text}

STEP 5: Booking Details
- Scroll to Booking Details section
- Enter email for Traveller 1: {get_traveller_details(1)['email']}
- Click to select email from dropdown
- Click "Confirm and save billing details" if appears
- Close any popup

STEP 6: Seat selection
- Click "Yes, I’m Sure" (Goibibo pre-selects seats)

STEP 7: Continue booking
- Scroll to "Skip to Cabs" → Click
- Click "Skip to Add-ons" → Click
- Click "Continue"
- Close any popup

STEP 8: Stop at Process to Pay page
- Do not proceed beyond this step
"""

    try:
        print("Starting flight agent...")
        agent = Agent(
            task=task,
            llm=ChatGoogle(model="gemini-flash-latest", api_key=GOOGLE_API_KEY),
            headless=False,
            vision=False
        )
        agent.run_sync()
        print("Flight task completed (stopped at Process to Pay page).")
    except Exception as e:
        print(f"Error in flight agent: {e}")
        raise e

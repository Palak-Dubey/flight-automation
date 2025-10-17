from browser_use import Agent, ChatGoogle
from dotenv import load_dotenv
import os
from datetime import datetime
import time


load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_GEMINI_API_KEY")
MMT_EMAIL = os.getenv("MMT_EMAIL")
MMT_PASSWORD = os.getenv("MMT_PASSWORD")
MMT_NAME = os.getenv("MMT_NAME")
MMT_MOBILE = os.getenv("MMT_MOBILE")

today_date = datetime.now().strftime("%d-%m-%Y")


agent_full = Agent(
    task=f"""
Fully automated MakeMyTrip flow: Login + Flight Booking (continuous)

-- Global Popup Handling --
- Whenever a popup, ad, or overlay appears during automation, close it automatically.

-- LOGIN FLOW --

1. Open https://www.makemytrip.com/ #This is the place holder
2. Click "Login or Create account" button
3. Select "Personal Account"
4. Enter email: {MMT_EMAIL} and click "Continue"

5. If password field appears first:
    - Enter password: {MMT_PASSWORD}
    - Click "Login"
    - Wait 45 seconds for human to manually enter OTP
    - Retry password automatically if "username/password is wrong" until OTP is sent
    - If "maximum login limit" error occurs → switch to "Via Mobile"
        - Click "Via Mobile"
        - Enter country code: 91
        - Enter mobile number: {MMT_MOBILE}
        - Wait 45 seconds for human to manually enter OTP

6. If mobile field appears first:
    - Enter country code: 91
    - Enter mobile number: {MMT_MOBILE}
    - Wait 60 seconds for human OTP entry
    - If password field appears after OTP:
        - Enter password: {MMT_PASSWORD}
        - Click "Login"
        - Retry password automatically if "username/password is wrong"
        - Do NOT use "Via Mobile" for username/password errors

7. If asked, enter name: {MMT_NAME}
8. After successful login, ensure redirection to homepage.

-- FLIGHT BOOKING FLOW --

1. On homepage, click "Flights"
2. Select "One Way"
3. Enter From city: Mumbai
4. Enter To city: Kolkata
5. Open date picker and select today's date: {today_date}
6. Open "Travellers & Class" dropdown
7. Select 1 traveller
8. Select class: Economy
9. Click "Apply"
10. Select special fare: Regular
11. Click "Search" button
12. Wait for flight results to load (approx 25 seconds)
13. Select the cheapest available flight
14. Do not click the Book Now Button stay on page for 15 sec

""",
    llm=ChatGoogle(model="gemini-flash-latest", api_key=GOOGLE_API_KEY),
    headless=False
)


agent_full.run_sync()

# Flight Automation Project

This project automates flight booking tasks on Goibibo using a combination of **Streamlit**, **FastAPI**, and the **browser_use** agent powered by Google Gemini API.

## Features

- Plan itineraries via a **Streamlit** frontend.
  
- Automate flight search and booking steps without proceeding to payment.
  
- Support for multiple travellers, trip types (One Way / Round Trip), and travel classes.
  
- Soft-coded traveller details via a `.env` file.
  
- FastAPI backend handles flight automation requests.

## Folder Structure

project-root/
│
├─ flight.py # Flight automation logic

├─ streamlit_app.py # Streamlit frontend

├─ app.py # FastAPI backend

├─ run_all.py # Script to run FastAPI + Streamlit together

├─ requirements.txt # Python dependencies

└─ .gitignore # Ignore .env and caches

##  Create a virtual environment

python -m venv venv

source venv/bin/activate  # Linux/Mac

venv\Scripts\activate     # Windows

##  Install dependencies

pip install -r requirements.txt

## Create a .env file in the project root and add your credentials:

GOOGLE_GEMINI_API_KEY=<your-key>

GOIBIBO_MOBILE=<your-mobile-number>

TRAVELLER1_NAME=<first-name>

TRAVELLER1_LASTNAME=<last-name>

TRAVELLER1_GENDER=<gender>

TRAVELLER1_NATIONALITY=<nationality>

TRAVELLER1_DOB_DAY=<day>

TRAVELLER1_DOB_MONTH=<month>

TRAVELLER1_DOB_YEAR=<year>

TRAVELLER1_EMAIL=<email>

# Repeat for additional travellers if needed


## Run the project

python run_all.py



 **Clone the repository**

git clone <https://github.com/Palak-Dubey/flight-automation.git>

cd flight-automation

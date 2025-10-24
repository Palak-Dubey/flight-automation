# run_all.py
import subprocess
import time
import requests

# Start FastAPI
fastapi_process = subprocess.Popen(["uvicorn", "app:app", "--reload"])
print("Starting FastAPI...")

# Wait until FastAPI is ready
timeout = 30  # maximum wait time in seconds
start_time = time.time()
while True:
    try:
        response = requests.get("http://127.0.0.1:8000/docs")
        if response.status_code == 200:
            print("FastAPI is ready!")
            break
    except requests.exceptions.ConnectionError:
        pass
    if time.time() - start_time > timeout:
        print("Timeout waiting for FastAPI. Exiting.")
        fastapi_process.terminate()
        exit(1)
    time.sleep(1)

# Start Streamlit
print("Starting Streamlit...")
subprocess.run(["streamlit", "run", "streamlit_app.py"])

# Note: When you close Streamlit, manually stop FastAPI (Ctrl+C)




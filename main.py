import threading
from app.pipeline import run_pipeline
import uvicorn

def start_pipeline():
    run_pipeline()

if __name__ == "__main__":
    thread = threading.Thread(target=start_pipeline)
    thread.start()
    uvicorn.run("app.api:app", host="0.0.0.0", port=8000)
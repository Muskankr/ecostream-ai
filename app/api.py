from fastapi import FastAPI
import random
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "EcoStream AI running"}

@app.get("/sensor")
def sensor():
    return [
        {
            "location": "Delhi",
            "temperature": random.randint(30,50),
            "humidity": random.randint(35,60),
            "air_quality": random.randint(50,90)
        }
    ]
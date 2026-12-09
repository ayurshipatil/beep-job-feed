
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Beep Job Feed API")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "https://beep-job-feed-frontend.vercel.app"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Beep Job Feed API",
        "status": "running"
    }


@app.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None,
    fresher_only: bool = True
):
    jobs = load()

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return results

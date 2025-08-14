from fastapi import FastAPI, APIRouter
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Dict, Any
import uuid
from datetime import datetime
import requests
from bs4 import BeautifulSoup

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]


# ------------ Scrapers for old website (read-only) ------------
BASE_URL = "https://www.lavoielactee.ch"


def fetch_html(path: str) -> str:
    url = path if path.startswith("http") else f"{BASE_URL}{path}"
    r = requests.get(url, timeout=15)
    r.raise_for_status()
    return r.text


def scrape_informations() -> Dict[str, Any]:
    # Primary info present on the homepage
    html = fetch_html("/")
    soup = BeautifulSoup(html, "html.parser")
    title_el = soup.find(id="texte_home_3")  # heading
    body_el = soup.find(id="texte_home_16")  # paragraphs block
    items = []
    if title_el and body_el:
        title = title_el.get_text(strip=True)
        # Convert breaks to newlines and join clean text
        for br in body_el.find_all("br"):
            br.replace_with("\n")
        body = body_el.get_text("\n", strip=True)
        items.append({"title": title, "body": body})

    years = [
        {"year": "2024-2025", "items": items},
        {"year": "2022-2023", "items": []},
        {"year": "2021-2022", "items": []},
        {"year": "2020-2021", "items": []},
        {"year": "2019-2020", "items": []},
    ]
    return {"years": years}


def scrape_articles() -> Dict[str, Any]:
    # The articles page lists years; contents appear to be nested views.
    # We return the years discovered for now, with empty items if not accessible.
    html = fetch_html("/divers-articles")
    soup = BeautifulSoup(html, "html.parser")
    years_texts = [t.get_text(strip=True) for t in soup.find_all(string=lambda s: isinstance(s, str) and s.startswith("Année scolaire:"))]
    years = []
    for y in years_texts:
        year = y.split(":", 1)[-1].strip()
        years.append({"year": year, "items": []})
    # Default ordering if detection fails
    if not years:
        years = [
            {"year": "2024-2025", "items": []},
            {"year": "2019-2020", "items": []},
            {"year": "2018-2019", "items": []},
        ]
    return {"years": years}


@api_router.get("/informations")
def api_informations():
    return scrape_informations()


@api_router.get("/articles")
def api_articles():
    return scrape_articles()


# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
import httpx
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

async def search_place(query_text: str):
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"

    params = {
        "query": query_text,
        "key": API_KEY
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)

        data = response.json()

    return data
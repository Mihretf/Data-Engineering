import aiohttp
import asyncio
import pandas as pd
from datetime import datetime
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("OPENWEATHER_API_KEY")

# Load list of US cities from CSV
cities_df = pd.read_csv("data/us_cities.csv")
us_cities = cities_df["city"].tolist()

data = []

async def fetch_weather(session, city):
    """Fetch weather for one city asynchronously"""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city},US&appid={api_key}&units=metric"
    try:
        async with session.get(url) as response:
            result = await response.json()
            if "main" in result:  # only save valid responses
                return {
                    "city": city,
                    "temp": result["main"]["temp"],
                    "humidity": result["main"]["humidity"],
                    "weather": result["weather"][0]["description"],
                    "timestamp": datetime.now()
                }
            else:
                print(f"⚠️ Failed for {city}: {result.get('message', 'Unknown error')}")
                return None
    except Exception as e:
        print(f"❌ Error for {city}: {e}")
        return None

async def main():
    """Fetch all cities in parallel"""
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_weather(session, city) for city in us_cities]
        results = await asyncio.gather(*tasks)
        for r in results:
            if r:
                data.append(r)

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Save to CSV (append if file exists)
    csv_file = "data/us_weather_data.csv"
    if os.path.exists(csv_file):
        df.to_csv(csv_file, mode="a", header=False, index=False)
    else:
        df.to_csv(csv_file, index=False)

    print(f"✅ Weather data for {len(df)} cities saved to {csv_file}")

if __name__ == "__main__":
    asyncio.run(main())

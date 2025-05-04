import requests
import logging
from bs4 import BeautifulSoup
import trafilatura
import json
import os
from datetime import datetime
from models import PollutionData, City, db

# Configure logging
logger = logging.getLogger(__name__)

def get_website_text_content(url: str) -> str:
    """
    This function takes a url and returns the main text content of the website.
    The text content is extracted using trafilatura and easier to understand.
    """
    try:
        # Send a request to the website
        downloaded = trafilatura.fetch_url(url)
        text = trafilatura.extract(downloaded)
        return text
    except Exception as e:
        logger.error(f"Error extracting text from {url}: {e}")
        return None

def fetch_air_quality_data(city_name, country_name):
    """
    Fetch air quality data for a specific city from WAQI API
    """
    try:
        # Using the World Air Quality Index project API
        api_key = os.environ.get("WAQI_API_KEY", "demo")  # Use demo key if not available
        url = f"https://api.waqi.info/feed/{city_name}/?token={api_key}"
        
        response = requests.get(url)
        data = response.json()
        
        if data["status"] == "ok":
            aqi = data["data"]["aqi"]
            
            # Extract individual pollutant data if available
            iaqi = data["data"].get("iaqi", {})
            pm25 = iaqi.get("pm25", {}).get("v")
            pm10 = iaqi.get("pm10", {}).get("v")
            o3 = iaqi.get("o3", {}).get("v")
            no2 = iaqi.get("no2", {}).get("v")
            so2 = iaqi.get("so2", {}).get("v")
            co = iaqi.get("co", {}).get("v")
            
            # Save to database
            pollution_data = PollutionData(
                city=city_name,
                country=country_name,
                aqi=aqi,
                pm25=pm25,
                pm10=pm10,
                o3=o3,
                no2=no2,
                so2=so2,
                co=co,
                timestamp=datetime.utcnow(),
                source="WAQI API"
            )
            
            db.session.add(pollution_data)
            db.session.commit()
            
            return pollution_data
        else:
            logger.warning(f"Failed to fetch air quality data for {city_name}: {data['data']}")
            return None
    except Exception as e:
        logger.error(f"Error fetching air quality data for {city_name}: {e}")
        return None

def fetch_water_quality_data(city_name, country_name):
    """
    This is a placeholder for water quality data scraping.
    In a real-world scenario, you would implement scraping from 
    a reliable water quality data source.
    """
    try:
        # This is a mock implementation as reliable water quality data APIs 
        # often require paid subscriptions
        # In a real implementation, you would scrape data from a reliable source
        
        # For now, let's update the existing pollution data with mock water quality info
        pollution_data = PollutionData.query.filter_by(city=city_name, country=country_name)\
                        .order_by(PollutionData.timestamp.desc()).first()
        
        if pollution_data:
            # In a real implementation, you would set actual values
            pollution_data.water_quality = None
            db.session.commit()
            
        return pollution_data
    except Exception as e:
        logger.error(f"Error fetching water quality data for {city_name}: {e}")
        return None

def fetch_all_pollution_data(city_name, country_name):
    """
    Fetch all types of pollution data for a city
    """
    air_data = fetch_air_quality_data(city_name, country_name)
    water_data = fetch_water_quality_data(city_name, country_name)
    
    # Return the most complete data we have
    if air_data:
        return air_data
    return water_data

def get_default_cities():
    """
    Return a list of default cities for pollution tracking
    """
    default_cities = [
        {"name": "New York", "country": "USA", "latitude": 40.7128, "longitude": -74.0060},
        {"name": "London", "country": "UK", "latitude": 51.5074, "longitude": -0.1278},
        {"name": "Paris", "country": "France", "latitude": 48.8566, "longitude": 2.3522},
        {"name": "Tokyo", "country": "Japan", "latitude": 35.6762, "longitude": 139.6503},
        {"name": "Beijing", "country": "China", "latitude": 39.9042, "longitude": 116.4074},
        {"name": "Delhi", "country": "India", "latitude": 28.7041, "longitude": 77.1025},
        {"name": "Sydney", "country": "Australia", "latitude": -33.8688, "longitude": 151.2093},
        {"name": "Cairo", "country": "Egypt", "latitude": 30.0444, "longitude": 31.2357},
        {"name": "Rio de Janeiro", "country": "Brazil", "latitude": -22.9068, "longitude": -43.1729},
        {"name": "Moscow", "country": "Russia", "latitude": 55.7558, "longitude": 37.6173}
    ]
    
    return default_cities

def initialize_cities():
    """
    Initialize the database with default cities if they don't exist
    """
    try:
        # Check if we already have cities in the database
        if City.query.count() == 0:
            default_cities = get_default_cities()
            
            for city_data in default_cities:
                city = City(
                    name=city_data["name"],
                    country=city_data["country"],
                    latitude=city_data["latitude"],
                    longitude=city_data["longitude"]
                )
                db.session.add(city)
            
            db.session.commit()
            logger.info("Default cities initialized successfully")
    except Exception as e:
        logger.error(f"Error initializing default cities: {e}")

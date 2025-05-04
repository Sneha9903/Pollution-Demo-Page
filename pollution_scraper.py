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

def fetch_water_pollution_data(city_name, country_name):
    """
    Fetch water pollution data for a specific city
    Sources could include government APIs, water quality monitoring databases, etc.
    """
    try:
        # In a real implementation, you would call an actual water quality API
        # Examples: Water Quality Portal (WQP), USGS Water Data, or EPA STORET
        
        # For demonstration, we'll scrape some data from water quality websites
        # or use publicly available datasets
        
        # Example URL to scrape from (not implemented in this demo):        
        # url = f"https://example-water-quality-site.org/data/{city_name}"
        # content = get_website_text_content(url)
        
        # Start with a new pollution data entry
        pollution_data = PollutionData(
            city=city_name,
            country=country_name,
            
            # Sample water quality data - in a real implementation, these would come from an API
            water_quality = 72.5,  # Example water quality index (0-100)
            dissolved_oxygen = 8.2,  # Dissolved oxygen in mg/L (healthy range: 6.5-8)
            ph_level = 7.4,  # pH level (healthy range: 6.5-8.5)
            turbidity = 5.2,  # Turbidity in NTU (healthy is < 10 NTU)
            water_temperature = 22.3,  # Water temperature in °C
            
            timestamp=datetime.utcnow(),
            source="Water Quality Data Sources"
        )
        
        db.session.add(pollution_data)
        db.session.commit()
        
        return pollution_data
    except Exception as e:
        logger.error(f"Error fetching water pollution data for {city_name}: {e}")
        return None

def fetch_soil_pollution_data(city_name, country_name):
    """
    Fetch soil pollution data for a specific city
    In a real-world scenario, you would implement scraping from reliable soil quality data sources
    """
    try:
        # In a real implementation, you would call an actual soil quality API or scrape data
        # from a reliable source like national environmental agencies or research databases
        
        # This is a demonstration implementation with educational sample data
        pollution_data = PollutionData.query.filter_by(city=city_name, country=country_name)\
                        .order_by(PollutionData.timestamp.desc()).first()
        
        if not pollution_data:
            pollution_data = PollutionData(
                city=city_name,
                country=country_name,
                timestamp=datetime.utcnow(),
                source="Soil Quality Data Sources"
            )
            
        # Sample soil quality data - in a real implementation, these would come from an API
        pollution_data.soil_contamination = 38.2  # Example soil contamination index (0-100, lower is better)
        pollution_data.heavy_metals = 2.4  # Heavy metals concentration (in ppm)
        pollution_data.pesticides = 0.8  # Pesticide levels (in ppm)
        pollution_data.soil_ph = 6.8  # Soil pH level (healthy range: 6.0-7.5)
            
        db.session.add(pollution_data)
        db.session.commit()
            
        return pollution_data
    except Exception as e:
        logger.error(f"Error fetching soil pollution data for {city_name}: {e}")
        return None
        
def fetch_noise_pollution_data(city_name, country_name):
    """
    Fetch noise pollution data for a specific city
    In a real-world scenario, you would implement scraping from noise pollution monitoring networks
    """
    try:
        # In a real implementation, you would call a noise monitoring API or scrape data
        # from urban noise maps or environmental noise monitoring stations
        
        pollution_data = PollutionData.query.filter_by(city=city_name, country=country_name)\
                        .order_by(PollutionData.timestamp.desc()).first()
        
        if not pollution_data:
            pollution_data = PollutionData(
                city=city_name,
                country=country_name,
                timestamp=datetime.utcnow(),
                source="Noise Pollution Monitoring Network"
            )
        
        # Sample noise pollution data - in a real implementation, these would come from an API
        pollution_data.noise_level = 65.3  # Average noise level in decibels (dB)
        pollution_data.noise_day = 68.7  # Daytime noise level (dB)
        pollution_data.noise_night = 59.2  # Nighttime noise level (dB)
        
        db.session.add(pollution_data)
        db.session.commit()
        
        return pollution_data
    except Exception as e:
        logger.error(f"Error fetching noise pollution data for {city_name}: {e}")
        return None

def fetch_light_pollution_data(city_name, country_name):
    """
    Fetch light pollution data for a specific city
    In a real-world scenario, you would implement scraping from light pollution monitoring sources
    """
    try:
        # In a real implementation, you would call a light pollution API or scrape data
        # from sources like the World Atlas of Night Sky Brightness or Light Pollution Science
        
        pollution_data = PollutionData.query.filter_by(city=city_name, country=country_name)\
                        .order_by(PollutionData.timestamp.desc()).first()
        
        if not pollution_data:
            pollution_data = PollutionData(
                city=city_name,
                country=country_name,
                timestamp=datetime.utcnow(),
                source="Light Pollution Atlas"
            )
            
        # Sample light pollution data - in a real implementation, these would come from an API
        pollution_data.light_pollution = 6.8  # Light pollution index (0-9 Bortle scale)
        pollution_data.sky_glow = 18.5  # Sky glow measurement (mcd/m2)
        pollution_data.artificial_brightness = 156  # Artificial brightness level (% above natural level)
        
        db.session.add(pollution_data)
        db.session.commit()
        
        return pollution_data
    except Exception as e:
        logger.error(f"Error fetching light pollution data for {city_name}: {e}")
        return None

def fetch_plastic_pollution_data(city_name, country_name):
    """
    Fetch plastic pollution data for a specific city
    In a real-world scenario, you would implement scraping from plastic pollution databases
    """
    try:
        # In a real implementation, you would call a plastic pollution API or scrape data
        # from sources like environmental research databases or waste management statistics
        
        pollution_data = PollutionData.query.filter_by(city=city_name, country=country_name)\
                        .order_by(PollutionData.timestamp.desc()).first()
        
        if not pollution_data:
            pollution_data = PollutionData(
                city=city_name,
                country=country_name,
                timestamp=datetime.utcnow(),
                source="Plastic Pollution Database"
            )
            
        # Sample plastic pollution data - in a real implementation, these would come from an API
        pollution_data.plastic_pollution = 62.4  # Plastic pollution index (0-100)
        pollution_data.plastic_waste = 248.6  # Plastic waste in tonnes per day
        pollution_data.microplastics = 5.2  # Microplastics concentration (particles per m3)
        
        db.session.add(pollution_data)
        db.session.commit()
        
        return pollution_data
    except Exception as e:
        logger.error(f"Error fetching plastic pollution data for {city_name}: {e}")
        return None

def fetch_all_pollution_data(city_name, country_name):
    """
    Fetch all types of pollution data for a city
    """
    # Start with water pollution data
    pollution_data = fetch_water_pollution_data(city_name, country_name)
    
    # Add soil pollution data
    fetch_soil_pollution_data(city_name, country_name)
    
    # Add noise pollution data
    fetch_noise_pollution_data(city_name, country_name)
    
    # Add light pollution data
    fetch_light_pollution_data(city_name, country_name)
    
    # Add plastic pollution data
    fetch_plastic_pollution_data(city_name, country_name)
    
    # Return the most complete data we have
    return pollution_data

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

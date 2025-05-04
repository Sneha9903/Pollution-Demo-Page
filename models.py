from app import db
from flask_login import UserMixin
from datetime import datetime


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    # ensure password hash field has length of at least 256
    password_hash = db.Column(db.String(256))


class PollutionData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    
    # Water pollution indicators
    water_quality = db.Column(db.Float)  # Water quality index 
    dissolved_oxygen = db.Column(db.Float)  # Dissolved oxygen (mg/L)
    ph_level = db.Column(db.Float)  # pH level
    turbidity = db.Column(db.Float)  # Turbidity (NTU)
    water_temperature = db.Column(db.Float)  # Water temperature (°C)
    
    # Soil pollution indicators
    soil_contamination = db.Column(db.Float)  # Soil contamination index
    heavy_metals = db.Column(db.Float)  # Heavy metals concentration
    pesticides = db.Column(db.Float)  # Pesticide levels
    soil_ph = db.Column(db.Float)  # Soil pH level
    
    # Noise pollution indicators
    noise_level = db.Column(db.Float)  # Noise level in decibels (dB)
    noise_day = db.Column(db.Float)  # Daytime noise level (dB)
    noise_night = db.Column(db.Float)  # Nighttime noise level (dB)
    
    # Light pollution indicators
    light_pollution = db.Column(db.Float)  # Light pollution index
    sky_glow = db.Column(db.Float)  # Sky glow measurement
    artificial_brightness = db.Column(db.Float)  # Artificial brightness level
    
    # Plastic pollution indicators
    plastic_pollution = db.Column(db.Float)  # Plastic pollution index
    plastic_waste = db.Column(db.Float)  # Plastic waste in tonnes
    microplastics = db.Column(db.Float)  # Microplastics concentration
    
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    source = db.Column(db.String(255))  # Source of the data

    def __repr__(self):
        return f"<PollutionData {self.city}, {self.country}>"


class City(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    
    def __repr__(self):
        return f"<City {self.name}, {self.country}>"

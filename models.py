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
    aqi = db.Column(db.Float)  # Air Quality Index
    pm25 = db.Column(db.Float)  # PM2.5 level
    pm10 = db.Column(db.Float)  # PM10 level
    o3 = db.Column(db.Float)  # Ozone level
    no2 = db.Column(db.Float)  # Nitrogen Dioxide level
    so2 = db.Column(db.Float)  # Sulfur Dioxide level
    co = db.Column(db.Float)  # Carbon Monoxide level
    water_quality = db.Column(db.Float)  # Water quality index if available
    noise_level = db.Column(db.Float)  # Noise pollution level if available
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

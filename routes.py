from flask import render_template, request, jsonify, redirect, url_for, flash
import logging
from models import PollutionData, City, db
from pollution_scraper import fetch_all_pollution_data, initialize_cities
from datetime import datetime, timedelta
from flask import current_app, g

# Configure logging
logger = logging.getLogger(__name__)

def register_routes(app):
    
    @app.before_request
    def before_request():
        # Add current year to all templates
        g.current_year = datetime.now().year
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/pollution')
    def pollution():
        # Initialize default cities if needed
        initialize_cities()
        
        # Get all available cities
        cities = City.query.all()
        
        # Get selected city from query parameter or use the first city as default
        selected_city_id = request.args.get('city_id')
        
        if selected_city_id:
            selected_city = City.query.get(selected_city_id)
        else:
            selected_city = cities[0] if cities else None
        
        # If we have a selected city, fetch its pollution data
        pollution_data = None
        if selected_city:
            # Check if we have recent data (within last 3 hours)
            recent_data = PollutionData.query.filter_by(
                city=selected_city.name,
                country=selected_city.country
            ).filter(
                PollutionData.timestamp > datetime.utcnow() - timedelta(hours=3)
            ).order_by(PollutionData.timestamp.desc()).first()
            
            if recent_data:
                pollution_data = recent_data
            else:
                # If no recent data, fetch new data
                pollution_data = fetch_all_pollution_data(selected_city.name, selected_city.country)
        
        return render_template(
            'pollution.html',
            cities=cities,
            selected_city=selected_city,
            pollution_data=pollution_data
        )
    
    @app.route('/api/pollution/<int:city_id>')
    def get_pollution_data(city_id):
        """API endpoint to get pollution data for a specific city"""
        try:
            city = City.query.get_or_404(city_id)
            
            # Check if we have recent data (within last 3 hours)
            recent_data = PollutionData.query.filter_by(
                city=city.name,
                country=city.country
            ).filter(
                PollutionData.timestamp > datetime.utcnow() - timedelta(hours=3)
            ).order_by(PollutionData.timestamp.desc()).first()
            
            if recent_data:
                pollution_data = recent_data
            else:
                # If no recent data, fetch new data
                pollution_data = fetch_all_pollution_data(city.name, city.country)
            
            if pollution_data:
                return jsonify({
                    'success': True,
                    'data': {
                        'city': pollution_data.city,
                        'country': pollution_data.country,
                        
                        # Water pollution data
                        'water_quality': pollution_data.water_quality,
                        'dissolved_oxygen': pollution_data.dissolved_oxygen,
                        'ph_level': pollution_data.ph_level,
                        'turbidity': pollution_data.turbidity,
                        'water_temperature': pollution_data.water_temperature,
                        
                        # Soil pollution data
                        'soil_contamination': pollution_data.soil_contamination,
                        'heavy_metals': pollution_data.heavy_metals,
                        'pesticides': pollution_data.pesticides,
                        'soil_ph': pollution_data.soil_ph,
                        
                        # Noise pollution data
                        'noise_level': pollution_data.noise_level,
                        'noise_day': pollution_data.noise_day,
                        'noise_night': pollution_data.noise_night,
                        
                        # Light pollution data
                        'light_pollution': pollution_data.light_pollution,
                        'sky_glow': pollution_data.sky_glow,
                        'artificial_brightness': pollution_data.artificial_brightness,
                        
                        # Plastic pollution data
                        'plastic_pollution': pollution_data.plastic_pollution,
                        'plastic_waste': pollution_data.plastic_waste,
                        'microplastics': pollution_data.microplastics,
                        
                        'timestamp': pollution_data.timestamp.isoformat(),
                        'source': pollution_data.source
                    }
                })
            else:
                return jsonify({
                    'success': False,
                    'error': f'No pollution data available for {city.name}'
                }), 404
        
        except Exception as e:
            logger.error(f"Error in get_pollution_data: {e}")
            return jsonify({
                'success': False,
                'error': 'An unexpected error occurred'
            }), 500
    
    @app.route('/api/search_city')
    def search_city():
        """API endpoint to search for cities"""
        query = request.args.get('q', '')
        
        if not query or len(query) < 2:
            return jsonify({
                'success': False,
                'error': 'Search query must be at least 2 characters'
            }), 400
        
        try:
            # Search for cities that match the query
            cities = City.query.filter(City.name.ilike(f"%{query}%")).all()
            
            results = [{
                'id': city.id,
                'name': city.name,
                'country': city.country
            } for city in cities]
            
            return jsonify({
                'success': True,
                'results': results
            })
        
        except Exception as e:
            logger.error(f"Error in search_city: {e}")
            return jsonify({
                'success': False,
                'error': 'An unexpected error occurred'
            }), 500
    
    @app.route('/api/cities')
    def get_cities():
        """API endpoint to get all available cities"""
        try:
            cities = City.query.all()
            
            results = [{
                'id': city.id,
                'name': city.name,
                'country': city.country,
                'latitude': city.latitude,
                'longitude': city.longitude
            } for city in cities]
            
            return jsonify({
                'success': True,
                'cities': results
            })
        
        except Exception as e:
            logger.error(f"Error in get_cities: {e}")
            return jsonify({
                'success': False,
                'error': 'An unexpected error occurred'
            }), 500

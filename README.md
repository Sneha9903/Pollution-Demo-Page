# Nature Tracker 🌍 

Nature Tracker is a full-stack web dashboard that monitors and visualizes environmental health metrics for cities worldwide. It tracks five key types of pollution: Water, Soil, and Plastic. 

This project demonstrates how to build a dynamic API, manage a database, and translate complex data into easy-to-read, interactive charts.

**Live Frontend:** [Pollution Demo Page](https://radiant-tapioca-6b0438.netlify.app/)

## ✨ Features
* **Interactive Data Visualization:** Uses Chart.js to display data through custom gauges, doughnut charts, radar charts, and bar graphs.
* **Smart Data Caching:** To make the app run lightning-fast and avoid overloading external data sources, the backend temporarily saves (caches) city data in a database for 3 hours.
* **Search & Select:** Users can search for specific cities or choose from a default list of global cities.
* **Responsive Design:** Built with Bootstrap to ensure the dashboard looks great on both desktop and mobile devices.

## 🛠️ Tech Stack
**Backend (The Engine):**
* **Python & Flask:** The lightweight framework powering the server and routing.
* **SQLAlchemy & PostgreSQL:** The database system used to store city information and cache pollution data.
* **Trafilatura & Requests:** Tools set up for web scraping and API data fetching.

**Frontend (The Visuals):**
* **HTML5, CSS3, JavaScript:** The core languages of the web interface.
* **Bootstrap:** Used for the dark-theme UI and responsive layout.
* **Chart.js:** The library used to draw the interactive pollution graphs.

## ⚙️ How It Works (Architecture)
1. **The Request:** The user selects a city on the frontend. JavaScript sends an asynchronous request to the Flask API (`/api/pollution/<city_id>`).
2. **The Pantry Check:** The Flask backend checks the database to see if we already have recent data (less than 3 hours old) for that city.
3. **Data Fetching:** If the data is fresh, it is served immediately. If it is old or missing, the app triggers a scraper simulation to generate new data, saves it to the database, and then sends it to the user.
4. **Rendering:** The frontend receives the fresh data and draws the charts on the screen.

*Note: Currently, the scraping engine (`pollution_scraper.py`) generates realistic mock data to ensure the demo is always stable, but the architecture is fully prepared to integrate with live environmental APIs.*

## 🚀 How to Run This Locally

If you want to run this project on your own computer, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Sneha9903/Pollution-Demo-Page
Install the required dependencies:

Bash

pip install -r requirements.txt
(Note: You can also use the included pyproject.toml if you are using a Nix/Replit environment).

Set up the database and run the app:

Bash

python main.py
View the website:
Open your web browser and go to http://localhost:5000

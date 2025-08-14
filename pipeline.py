import schedule
import time
import requests
import sqlite3
import os
import logging
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Check if .env file exists
if not os.path.exists(".env"):
    logger.error("Error: .env file not found in current directory")
    exit(1)

load_dotenv()

def update_facility_data():
    client_id = os.getenv("FASTA_CLIENT_ID")
    api_key = os.getenv("FASTA_API_KEY")
    if not client_id or not api_key:
        logger.error("Missing FASTA_CLIENT_ID or FASTA_API_KEY in .env")
        with open(".env", "r") as f:
            logger.error(f"Contents of .env:\n{f.read()}")
        return
    
    # List of confirmed station numbers
    station_numbers = [1, 530]  # Aachen Hbf, Berlin Ostbahnhof
    conn = sqlite3.connect("facilities.db")
    cursor = conn.cursor()
    
    for station_number in station_numbers:
        try:
            logger.info(f"Fetching data from FaSta API (/stations/{station_number})...")
            response = requests.get(
                f"https://apis.deutschebahn.com/db-api-marketplace/apis/fasta/v2/stations/{station_number}",
                headers={
                    "DB-Client-ID": client_id,
                    "DB-Api-Key": api_key,
                    "Accept": "application/json"
                },
                timeout=10
            )
            response.raise_for_status()
            data = response.json().get("facilities", [])
            logger.info(f"Received {len(data)} facilities for station {station_number}")
            
            for facility in data:
                cursor.execute(
                    """
                    INSERT INTO facilities (stationnumber, equipmentnumber, type, state, description, geocoordX, geocoordY, operatorname, stateExplanation, timestamp)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
                    """,
                    (
                        facility.get("stationnumber", 0),
                        facility.get("equipmentnumber", 0),
                        facility.get("type", ""),
                        facility.get("state", ""),
                        facility.get("description", ""),
                        facility.get("geocoordX", 0.0),
                        facility.get("geocoordY", 0.0),
                        facility.get("operatorname", ""),
                        facility.get("stateExplanation", ""),
                    ),
                )
            conn.commit()
        except requests.HTTPError as e:
            if e.response.status_code == 404:
                logger.warning(f"Station {station_number} not found in FaSta API")
            else:
                logger.error(f"API request failed for station {station_number}: {e}")
                logger.error(f"Response text: {e.response.text if e.response else 'No response'}")
        except requests.RequestException as e:
            logger.error(f"API request failed for station {station_number}: {e}")
            logger.error(f"Response text: {e.response.text if e.response else 'No response'}")
        except sqlite3.Error as e:
            logger.error(f"Database error: {e}")
    
    conn.close()
    logger.info("Data saved to database")

# Initialize database
try:
    conn = sqlite3.connect("facilities.db")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS facilities (
            stationnumber INTEGER,
            equipmentnumber INTEGER,
            type TEXT,
            state TEXT,
            description TEXT,
            geocoordX REAL,
            geocoordY REAL,
            operatorname TEXT,
            stateExplanation TEXT,
            timestamp DATETIME
        )
        """
    )
    conn.commit()
    conn.close()
    logger.info("Database initialized")
except sqlite3.Error as e:
    logger.error(f"Database initialization failed: {e}")

# Run once immediately for testing
update_facility_data()

schedule.every(15).minutes.do(update_facility_data)

if __name__ == "__main__":
    logger.info("Starting pipeline...")
    while True:
        schedule.run_pending()
        time.sleep(60)
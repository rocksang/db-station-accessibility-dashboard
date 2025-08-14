import requests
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

# Load .env and debug
load_dotenv()
client_id = os.getenv("FASTA_CLIENT_ID")
api_key = os.getenv("FASTA_API_KEY")

logger.info(f"Current directory: {os.getcwd()}")
logger.info(f".env file exists: {os.path.exists('.env')}")
logger.info(f"FASTA_CLIENT_ID: {client_id if client_id else 'Not set'}")
logger.info(f"FASTA_API_KEY: {'*' * len(api_key) if api_key else 'Not set'}")

if not client_id or not api_key:
    logger.error("Error: FASTA_CLIENT_ID or FASTA_API_KEY missing in .env")
    with open(".env", "r") as f:
        logger.error(f"Contents of .env:\n{f.read()}")
    exit(1)

# Test 1: Standard DB-Client-ID and DB-Api-Key headers
logger.info("Testing with DB-Client-ID and DB-Api-Key...")
try:
    response = requests.get(
        "https://apis.deutschebahn.com/db-api-marketplace/apis/fasta/v2/facilities",
        headers={
            "DB-Client-ID": client_id,
            "DB-Api-Key": api_key,
            "Accept": "application/json"
        },
        timeout=10
    )
    response.raise_for_status()
    logger.info("Success (DB-Client-ID/DB-Api-Key): %s", response.json()[:5])
except requests.RequestException as e:
    logger.error(f"Failed (DB-Client-ID/DB-Api-Key): {e}")
    logger.error(f"Response text: {e.response.text if e.response else 'No response'}")

# Test 2: Case variation (DB-Client-Id/DB-Api-Key)
logger.info("Testing with DB-Client-Id and DB-Api-Key...")
try:
    response = requests.get(
        "https://apis.deutschebahn.com/db-api-marketplace/apis/fasta/v2/facilities",
        headers={
            "DB-Client-Id": client_id,
            "DB-Api-Key": api_key,
            "Accept": "application/json"
        },
        timeout=10
    )
    response.raise_for_status()
    logger.info("Success (DB-Client-Id/DB-Api-Key): %s", response.json()[:5])
except requests.RequestException as e:
    logger.error(f"Failed (DB-Client-Id/DB-Api-Key): {e}")
    logger.error(f"Response text: {e.response.text if e.response else 'No response'}")

# Test 3: Bearer token (API key only)
logger.info("Testing with Bearer token...")
try:
    response = requests.get(
        "https://apis.deutschebahn.com/db-api-marketplace/apis/fasta/v2/facilities",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json"
        },
        timeout=10
    )
    response.raise_for_status()
    logger.info("Success (Bearer): %s", response.json()[:5])
except requests.RequestException as e:
    logger.error(f"Failed (Bearer): {e}")
    logger.error(f"Response text: {e.response.text if e.response else 'No response'}")

# Test 4: Alternative endpoint (/stations/1)
logger.info("Testing alternative endpoint /stations/1...")
try:
    response = requests.get(
        "https://apis.deutschebahn.com/db-api-marketplace/apis/fasta/v2/stations/1",
        headers={
            "DB-Client-ID": client_id,
            "DB-Api-Key": api_key,
            "Accept": "application/json"
        },
        timeout=10
    )
    response.raise_for_status()
    logger.info("Success (/stations/1): %s", response.json())
except requests.RequestException as e:
    logger.error(f"Failed (/stations/1): {e}")
    logger.error(f"Response text: {e.response.text if e.response else 'No response'}")
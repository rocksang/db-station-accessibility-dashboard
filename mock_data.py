import sqlite3
from datetime import datetime, timedelta

# Mock data for confirmed stations with varied timestamps
mock_data = [
    # Day 1: 7 days ago
    {
        "stationnumber": 1,  # Aachen Hbf
        "equipmentnumber": 10881242,
        "type": "ELEVATOR",
        "state": "ACTIVE",
        "description": "zu Gleis 1",
        "geocoordX": 6.0911305,
        "geocoordY": 50.7680045,
        "operatorname": "DB InfraGO",
        "stateExplanation": "available",
        "timestamp": (datetime.now() - timedelta(days=6)).strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 1,
        "equipmentnumber": 10881243,
        "type": "ELEVATOR",
        "state": "INACTIVE",
        "description": "zu Gleis 8/9",
        "geocoordX": 6.0914006,
        "geocoordY": 50.7675157,
        "operatorname": "DB InfraGO",
        "stateExplanation": "under maintenance",
        "timestamp": (datetime.now() - timedelta(days=6)).strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 530,  # Berlin Ostbahnhof
        "equipmentnumber": 10891345,
        "type": "ESCALATOR",
        "state": "ACTIVE",
        "description": "Platform 1 escalator",
        "geocoordX": 13.434567,
        "geocoordY": 52.510123,
        "operatorname": "DB InfraGO",
        "stateExplanation": "available",
        "timestamp": (datetime.now() - timedelta(days=6)).strftime("%Y-%m-%d %H:%M:%S")
    },
    # Day 3: 5 days ago
    {
        "stationnumber": 1,
        "equipmentnumber": 10881242,
        "type": "ELEVATOR",
        "state": "INACTIVE",
        "description": "zu Gleis 1",
        "geocoordX": 6.0911305,
        "geocoordY": 50.7680045,
        "operatorname": "DB InfraGO",
        "stateExplanation": "power outage",
        "timestamp": (datetime.now() - timedelta(days=4)).strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 1,
        "equipmentnumber": 10881243,
        "type": "ELEVATOR",
        "state": "ACTIVE",
        "description": "zu Gleis 8/9",
        "geocoordX": 6.0914006,
        "geocoordY": 50.7675157,
        "operatorname": "DB InfraGO",
        "stateExplanation": "available",
        "timestamp": (datetime.now() - timedelta(days=4)).strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 530,
        "equipmentnumber": 10891345,
        "type": "ESCALATOR",
        "state": "INACTIVE",
        "description": "Platform 1 escalator",
        "geocoordX": 13.434567,
        "geocoordY": 52.510123,
        "operatorname": "DB InfraGO",
        "stateExplanation": "under maintenance",
        "timestamp": (datetime.now() - timedelta(days=4)).strftime("%Y-%m-%d %H:%M:%S")
    },
    # Day 5: 3 days ago
    {
        "stationnumber": 1,
        "equipmentnumber": 10881242,
        "type": "ELEVATOR",
        "state": "ACTIVE",
        "description": "zu Gleis 1",
        "geocoordX": 6.0911305,
        "geocoordY": 50.7680045,
        "operatorname": "DB InfraGO",
        "stateExplanation": "available",
        "timestamp": (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 1,
        "equipmentnumber": 10881243,
        "type": "ELEVATOR",
        "state": "ACTIVE",
        "description": "zu Gleis 8/9",
        "geocoordX": 6.0914006,
        "geocoordY": 50.7675157,
        "operatorname": "DB InfraGO",
        "stateExplanation": "available",
        "timestamp": (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 530,
        "equipmentnumber": 10891345,
        "type": "ESCALATOR",
        "state": "INACTIVE",
        "description": "Platform 1 escalator",
        "geocoordX": 13.434567,
        "geocoordY": 52.510123,
        "operatorname": "DB InfraGO",
        "stateExplanation": "under maintenance",
        "timestamp": (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S")
    },
    # Day 7: Today
    {
        "stationnumber": 1,
        "equipmentnumber": 10881242,
        "type": "ELEVATOR",
        "state": "ACTIVE",
        "description": "zu Gleis 1",
        "geocoordX": 6.0911305,
        "geocoordY": 50.7680045,
        "operatorname": "DB InfraGO",
        "stateExplanation": "available",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 1,
        "equipmentnumber": 10881243,
        "type": "ELEVATOR",
        "state": "INACTIVE",
        "description": "zu Gleis 8/9",
        "geocoordX": 6.0914006,
        "geocoordY": 50.7675157,
        "operatorname": "DB InfraGO",
        "stateExplanation": "under maintenance",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "stationnumber": 530,
        "equipmentnumber": 10891345,
        "type": "ESCALATOR",
        "state": "ACTIVE",
        "description": "Platform 1 escalator",
        "geocoordX": 13.434567,
        "geocoordY": 52.510123,
        "operatorname": "DB InfraGO",
        "stateExplanation": "available",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
]

# Clear existing data to avoid duplicates
conn = sqlite3.connect("facilities.db")
cursor = conn.cursor()
cursor.execute("DELETE FROM facilities")  # Clear table
conn.commit()

# Insert mock data
for facility in mock_data:
    cursor.execute(
        """
        INSERT INTO facilities (stationnumber, equipmentnumber, type, state, description, geocoordX, geocoordY, operatorname, stateExplanation, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
            facility.get("timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        ),
    )
conn.commit()
conn.close()
print("Mock data inserted")
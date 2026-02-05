from app import app, db, NetworkLog, init_db

def seed_data():
    with app.app_context():
        # Ensure DB tables exist
        init_db()
        
        # Check if we already have data
        if NetworkLog.query.count() > 0:
            print("Database already contains data. Skipping seed.")
            return

        print("Seeding database with sample logs...")
        
        logs = [
            NetworkLog(source="System-Boot", message="System initialized successfully", level="INFO"),
            NetworkLog(source="Router-Gateway", message="Connection established with ISP", level="INFO"),
            NetworkLog(source="Sensor-Temp-01", message="Temperature threshold approaching limit", level="WARNING"),
            NetworkLog(source="firewall-main", message="Suspicious packet dropped from 192.168.1.105", level="WARNING"),
            NetworkLog(source="Switch-L2-03", message="Port 14 link down", level="ERROR"),
            NetworkLog(source="UPS-Main", message="Battery level critical (15%)", level="CRITICAL"),
            NetworkLog(source="Router-Gateway", message="Latency spike detected (300ms)", level="WARNING"),
            NetworkLog(source="System-Monitor", message="All services running", level="INFO"),
        ]
        
        for log in logs:
            db.session.add(log)
        
        db.session.commit()
        print(f"Added {len(logs)} sample logs.")

if __name__ == "__main__":
    seed_data()

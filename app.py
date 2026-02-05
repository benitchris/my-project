import os
from datetime import datetime
from flask import Flask, render_template, jsonify, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

# Initialize Flask app
app = Flask(__name__)

# Configure Database
# Use absolute path to ensure DB is created in the right place
basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL') or 'sqlite:///' + db_path
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize Database
db = SQLAlchemy(app)
print(f"DEBUG: Connecting to database at {app.config['SQLALCHEMY_DATABASE_URI']}")

# --- Models ---
class NetworkLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    source = db.Column(db.String(50), nullable=False) # e.g., "Router-1", "Sensor-A"
    message = db.Column(db.String(200), nullable=False)
    level = db.Column(db.String(20), default='INFO') # INFO, WARNING, ERROR, CRITICAL

    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat(),
            'source': self.source,
            'message': self.message,
            'level': self.level
        }

# --- Routes ---

@app.route('/')
def dashboard():
    # Fetch recent logs, newest first
    logs = NetworkLog.query.order_by(NetworkLog.timestamp.desc()).limit(50).all()
    # Count stats
    total_logs = NetworkLog.query.count()
    error_count = NetworkLog.query.filter_by(level='ERROR').count()
    warning_count = NetworkLog.query.filter_by(level='WARNING').count()
    
    return render_template('dashboard.html', 
                           logs=logs, 
                           total_logs=total_logs, 
                           error_count=error_count, 
                           warning_count=warning_count)

@app.route('/api/logs', methods=['GET', 'POST'])
def api_logs():
    if request.method == 'POST':
        data = request.get_json()
        new_log = NetworkLog(
            source=data.get('source', 'Unknown'),
            message=data.get('message', 'No message'),
            level=data.get('level', 'INFO')
        )
        db.session.add(new_log)
        db.session.commit()
        return jsonify(new_log.to_dict()), 201
    
    logs = NetworkLog.query.order_by(NetworkLog.timestamp.desc()).all()
    return jsonify([log.to_dict() for log in logs])

# Helper to create DB if not exists (call manually or runs on first request if we hook it up)
def init_db():
    with app.app_context():
        db.create_all()

if __name__ == '__main__':
    # Ensure DB exists
    if not os.path.exists(os.path.join(basedir, 'database.db')):
        init_db()
        print("Database initialized.")
    
    app.run(debug=True)

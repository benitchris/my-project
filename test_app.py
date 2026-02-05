import unittest
import os
os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
from app import app, db

class EmergencyNetworkTestCase(unittest.TestCase):
    def setUp(self):
        # Configure app for testing
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = app.test_client()
        
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_dashboard_load(self):
        """Test that the dashboard loads correctly"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Emergency Network', response.data)
        self.assertIn(b'Total Logs', response.data)

    def test_api_post_log(self):
        """Test adding a log via API"""
        response = self.client.post('/api/logs', json={
            'source': 'Test-Source',
            'message': 'Test Message',
            'level': 'INFO'
        })
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data['source'], 'Test-Source')

    def test_api_get_logs(self):
        """Test retrieving logs API"""
        # First add a log
        self.client.post('/api/logs', json={
            'source': 'Test-Source',
            'message': 'Test Message',
            'level': 'INFO'
        })
        
        response = self.client.get('/api/logs')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['source'], 'Test-Source')

if __name__ == '__main__':
    unittest.main()

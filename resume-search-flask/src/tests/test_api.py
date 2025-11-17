from flask import json, Flask
from flask.testing import FlaskClient
import pytest

# Assuming the Flask app is created in app.py and the routes are defined in routes.py
from src.app import app

@pytest.fixture
def client() -> FlaskClient:
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_upload_resume(client: FlaskClient):
    with open('test_resume.pdf', 'rb') as resume_file:
        response = client.post('/api/upload', data={'file': resume_file})
    assert response.status_code == 200
    assert b'Resume uploaded successfully' in response.data

def test_search_candidates(client: FlaskClient):
    response = client.get('/api/search?name=John Doe')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)  # Ensure the response is a list
    # Add more assertions based on expected search results

def test_invalid_file_upload(client: FlaskClient):
    response = client.post('/api/upload', data={'file': 'not_a_file'})
    assert response.status_code == 400
    assert b'Invalid file type' in response.data

def test_search_no_results(client: FlaskClient):
    response = client.get('/api/search?name=Nonexistent Candidate')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data == []  # Expecting an empty list for no results
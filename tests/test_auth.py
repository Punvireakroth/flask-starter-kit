from flask import current_app
import pytest

@pytest.fixture
def client():
    from app import create_app
    app = create_app()
    with app.test_client() as client:
        yield client

def test_login(client):
    response = client.post('/auth/login', data={
        'username': 'testuser',
        'password': 'testpassword'
    })
    assert response.status_code == 200
    assert b'Welcome, testuser' in response.data

def test_logout(client):
    client.post('/auth/login', data={
        'username': 'testuser',
        'password': 'testpassword'
    })
    response = client.get('/auth/logout')
    assert response.status_code == 302
    assert b'You have been logged out' in response.data

def test_registration(client):
    response = client.post('/auth/register', data={
        'username': 'newuser',
        'password': 'newpassword',
        'confirm_password': 'newpassword'
    })
    assert response.status_code == 200
    assert b'Registration successful' in response.data

def test_login_invalid(client):
    response = client.post('/auth/login', data={
        'username': 'wronguser',
        'password': 'wrongpassword'
    })
    assert response.status_code == 200
    assert b'Invalid username or password' in response.data
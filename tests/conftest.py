# contents of /flask-starter-kit/flask-starter-kit/tests/conftest.py

import pytest
from app import create_app
from flask_sqlalchemy import SQLAlchemy

@pytest.fixture(scope='session')
def app():
    app = create_app('testing')
    yield app

@pytest.fixture(scope='session')
def client(app):
    return app.test_client()

@pytest.fixture(scope='session')
def init_database(app):
    db = SQLAlchemy(app)
    with app.app_context():
        db.create_all()
        yield db
        db.drop_all()
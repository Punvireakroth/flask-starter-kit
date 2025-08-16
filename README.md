# Flask Starter Kit

Flask is an unopinionated micro-framework that gives you the freedom and flexibility to build applications. But that also means dealing with overhead of repetitive setup before you can even start building features.

Our **Flask Starter Kit** provides everything you need and nothing you don't. It comes with a clean, minimal, and production-ready foundation for your projects, so you can focus on building and shipping your app instead of reinventing the wheel.

## Features

- **Production Ready**: Configured for development, testing, and production environments
- **Authentication**: Built-in user authentication with Flask-Login
- **Database**: SQLAlchemy ORM with Flask-Migrate for database migrations
- **Testing**: Comprehensive test suite with pytest
- **Configuration**: Environment-based configuration management
- **Forms**: WTForms integration for secure form handling
- **Blueprints**: Modular application structure with blueprints

## Project Structure

```
flask-starter-kit/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── utils.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   ├── models.py
│   │   └── routes.py
│   ├── main/
│   │   ├── __init__.py
│   │   ├── errors.py
│   │   └── routes.py
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   └── templates/
│       ├── auth/
│       ├── errors/
│       └── main/
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_main.py
├── migrations/
├── config.py
├── requirements.txt
├── .env.example
├── .flaskenv
├── .gitignore
├── run.py
└── README.md
```

## Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/flask-starter-kit.git
   cd flask-starter-kit
   ```

2. **Create and activate virtual environment:**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # On macOS/Linux:
   source venv/bin/activate
   # On Windows:
   # venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env file with your configuration
   ```

5. **Initialize the database:**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

6. **Run the application:**
   ```bash
   # Development
   flask run
   
   # Or using Python directly
   python run.py
   ```

The application will be available at `http://localhost:5000`

## Development Workflow

### Running in Development Mode
```bash
# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Set Flask environment (optional, already set in .flaskenv)
export FLASK_ENV=development

# Run the application
flask run
```

### Database Migrations
```bash
# Create a new migration
flask db migrate -m "Description of changes"

# Apply migrations
flask db upgrade

# Downgrade migrations (if needed)
flask db downgrade
```

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py

# Run tests in verbose mode
pytest -v
```

## Production Deployment

### Using Gunicorn (Recommended)
```bash
# Install gunicorn (already in requirements.txt)
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app

# Or with a configuration file
gunicorn -c gunicorn.conf.py run:app
```

### Environment Configuration
Set the following environment variables for production:
```bash
export FLASK_ENV=production
export SECRET_KEY=your-secret-key
export DATABASE_URI=your-database-url
```

### Systemd Service (Linux)
Create a systemd service file for production deployment:

```ini
[Unit]
Description=Flask Starter Kit
After=network.target

[Service]
User=your-user
Group=your-group
WorkingDirectory=/path/to/flask-starter-kit
Environment=PATH=/path/to/flask-starter-kit/venv/bin
ExecStart=/path/to/flask-starter-kit/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 run:app
Restart=always

[Install]
WantedBy=multi-user.target
```

## Configuration

The application uses environment-based configuration:

- **Development**: SQLite database, debug mode enabled
- **Production**: PostgreSQL/MySQL database, debug mode disabled
- **Testing**: In-memory SQLite database, testing mode enabled

## Environment Variables

Copy `.env.example` to `.env` and configure:

```env
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=your-secret-key
DATABASE_URI=sqlite:///your_database.db
DEBUG=True
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Testing

The project includes comprehensive tests:

- Unit tests for models and utilities
- Integration tests for routes and authentication
- Configuration tests for different environments

Run tests with:
```bash
pytest
```

## License

This project is licensed under the MIT License.

## Support

If you encounter any issues or have questions, please open an issue on GitHub.
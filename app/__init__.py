import os
from pathlib import Path
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from config import Config

db = SQLAlchemy()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    csrf.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()
        from app.models import Service
        if Service.query.count() == 0:
            defaults = [
                ("Astrology Consultation", "Personalised astrology guidance based on the details you choose to share.", "✦"),
                ("Numerology Consultation", "Explore the meaning and patterns associated with numbers in your life.", "№"),
                ("Residential Vastu", "Vastu consultation for existing homes and new residential spaces.", "⌂"),
                ("Commercial Vastu", "Vastu guidance for offices, shops and commercial premises.", "▦"),
                ("Industrial Vastu", "Vastu consultation for factories and industrial spaces.", "⌘"),
            ]
            for title, description, icon in defaults:
                db.session.add(Service(title=title, description=description, icon=icon, active=True))
            db.session.commit()
    return app

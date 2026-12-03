from flask import Flask
from application.config import LocalDevelopmentConfig
from application.database import db
from application.models import User
from application.security import jwt
from flask_cors import CORS
from application.celery_init import celery_init_app
from celery.schedules import crontab
app = None

def create_app():
    app = Flask(__name__)
    app.config.from_object(LocalDevelopmentConfig)
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)
    # api.init_app(app)
    app.app_context().push()
    return app


app = create_app()
celery = celery_init_app(app)
celery.autodiscover_tasks()

# sccheduling the celery task
@celery.on_after_finalize.connect 
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(
        crontab(day_of_month=1, hour=9, minute=0),  # 9 AM on the 1st; use crontab(minute='*/2') to demo
        monthly_parking_report.s(),
        name="Monthly parking report"
    )
from application.routes import *

if __name__ == "__main__":
    app.run()

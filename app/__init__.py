import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config
import logging


app= Flask(__name__)


app.config.from_object(Config)
app.secret_key = os.environ["MUSICDB_SECRET_KEY"]
db = SQLAlchemy(app)

migrate = Migrate(app,db)

#from app.appconfig import AppConfig



from app import routes, models, errors

with app.app_context():
    routes.appinit()





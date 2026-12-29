from flask import Flask, app  #import the Flask class from the flask module to create a Flask application
from .extensions import db, migrate  #import the db and migrate objects from the extensions module to initialize the database and migration extensions
from .config import BaseConfig, DevelopmentConfig, TestingConfig, ProductionConfig  #import the configuration classes from the config module
from dotenv import load_dotenv  #import the load_dotenv function from the dotenv module to load environment variables from a .env file
from .models import User

load_dotenv()  #load environment variables from a .env file

import os  #import the os module to access environment variables


# function to create the Flask application
def create_app(config_name):
    # create the Flask application
    app = Flask(__name__)
    # set the configuration for the application based on the provided config_name
    if not config_name:
        config_name = os.getenv("FLASK_ENV", "development")  #default to development if no config_name is provided
    if config_name == "development":
        app.config.from_object(DevelopmentConfig)
    elif config_name == "testing":
        app.config.from_object(TestingConfig)
    elif config_name == "production":
        app.config.from_object(ProductionConfig)
    else:
        app.config.from_object(BaseConfig)
    print("ACTIVE CONFIG:", config_name)
    print("ENV DATABASE_URL:", os.getenv("DATABASE_URL"))
    print("FLASK CONFIG URI:", app.config.get("SQLALCHEMY_DATABASE_URI"))

    # initialize the database and migration extensions with the application
    db.init_app(app)
    # initialize the migration extension with the application and the database
    migrate.init_app(app, db)

    # import and register the blueprint for the application
    from .views import bp
    app.register_blueprint(bp)

    # return the created Flask application
    return app
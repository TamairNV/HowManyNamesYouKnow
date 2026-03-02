from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask import Flask
from flask_wtf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import logging
from scripts.sqlManager import *
from config import Config


csrf = CSRFProtect()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)
def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    csrf.init_app(app)
    limiter.init_app(app)


    from .routes import main
    app.register_blueprint(main)



    return app
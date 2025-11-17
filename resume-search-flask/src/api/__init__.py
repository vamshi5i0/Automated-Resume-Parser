from flask import Blueprint

# Use '/api' prefix so routes are mounted under '/api/...'
api = Blueprint('api', __name__, url_prefix='/api')

from . import routes
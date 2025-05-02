from flask import Blueprint, request
from flask_cors import CORS

from services.user import (
  is_user_exists,
  create_user,
  get_user,
  delete_user,
  update_user,
)

user_bp = Blueprint("user", __name__, url_prefix="/user")

CORS(
    user_bp, resources={r"/*": {"origins": ["http://localhost:*"], "methods": ["GET", "POST", "PUT", "DELETE"]}}
)
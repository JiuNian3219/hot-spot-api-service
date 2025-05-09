# blueprints/baidutieba.py
from flask import Blueprint, request
from flask_cors import CORS
from services.baidutieba import get_baidutieba_hotspot_from_db, get_baidutieba_hotspot_from_db_page
from blueprints.utils import response_error, response_success, is_page_out_of_bounds

baidutieba_bp = Blueprint("baidutieba", __name__, url_prefix="/baidutieba")

CORS(
    baidutieba_bp, resources={r"/*": {"origins": "http://localhost:5173", "methods": ["GET"], "supports_credentials": True}}
)

@baidutieba_bp.route("/hot", methods=["GET"])
def get_baidutieba_hotspot():
    """
    获取百度贴吧热议榜数据

    测试地址：http://127.0.0.1:5000/baidutieba/hot
    """
    # 调用服务层函数获取数据
    result = get_baidutieba_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@baidutieba_bp.route("/hot/page", methods=["GET"])
def get_baidutieba_hotspot_page():
    """
    获取百度贴吧热议榜分页数据

    测试地址：http://127.0.0.1:5000/baidutieba/hot/page?page=1&page_size=10
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_baidutieba_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)
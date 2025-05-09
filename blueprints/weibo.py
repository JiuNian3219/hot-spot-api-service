from flask import Blueprint, request
from flask_cors import CORS

from services.weibo import (
    get_weibo_top_from_db,
    get_weibo_hotspot_from_db,
    get_weibo_hotspot_from_db_page)
from blueprints.utils import response_error, response_success, is_page_out_of_bounds

weibo_bp = Blueprint("weibo", __name__, url_prefix="/weibo")

CORS(
    weibo_bp, resources={r"/*": {"origins": "http://localhost:5173", "methods": ["GET"], "supports_credentials": True}}
)

@weibo_bp.route("/top", methods=["GET"])
def get_weibo_top():
    """
    获取微博置顶数据

    测试地址：http://127.0.0.1:5000/weibo/top
    """
    # 调用服务层函数获取数据
    result = get_weibo_top_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@weibo_bp.route("/hot", methods=["GET"])
def get_weibo_hotspot():
    """
    获取微博热搜数据

    测试地址：http://127.0.0.1:5000/weibo/hot
    """
    # 调用服务层函数获取数据
    result = get_weibo_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)

@weibo_bp.route("/hot/page", methods=["GET"])
def get_weibo_hotspot_page():
    """
    获取微博热搜分页数据

    测试地址：http://127.0.0.1:5000/weibo/hot/page?page=1&page_size=10
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_weibo_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)

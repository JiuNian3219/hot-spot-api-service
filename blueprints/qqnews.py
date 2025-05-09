from flask import Blueprint, request
from flask_cors import CORS
from services.qqnews import (
    get_qqnews_top_from_db,
    get_qqnews_hotspot_from_db,
    get_qqnews_hotquestion_from_db,
    get_qqnews_hotspot_from_db_page,
    get_qqnews_hotquestion_from_db_page,
)

from blueprints.utils import response_error, response_success, is_page_out_of_bounds

qqnews_bp = Blueprint("qqnews", __name__, url_prefix="/qqnews")

CORS(
    qqnews_bp, resources={r"/*": {"origins": "http://localhost:5173", "methods": ["GET"], "supports_credentials": True}}
)

@qqnews_bp.route("/top", methods=["GET"])
def get_qqnews_top():
    """
    获取腾讯新闻置顶数据

    测试地址：http://127.0.0.1:5000/qqnews/top
    """
    # 调用服务层函数获取数据
    result = get_qqnews_top_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@qqnews_bp.route("/hot", methods=["GET"])
def get_qqnews_hotspot():
    """
    获取腾讯新闻热点数据

    测试地址：http://127.0.0.1:5000/qqnews/hot
    """
    # 调用服务层函数获取数据
    result = get_qqnews_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@qqnews_bp.route("/hot-qa", methods=["GET"])
def get_qqnews_hotquestion():
    """
    获取腾讯新闻热问数据

    测试地址：http://127.0.0.1:5000/qqnews/hot-qa
    """
    # 调用服务层函数获取数据
    result = get_qqnews_hotquestion_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@qqnews_bp.route("/hot/page", methods=["GET"])
def get_qqnews_hotspot_page():
    """
    获取腾讯新闻热点分页数据

    测试地址：http://127.0.0.1:5000/qqnews/hot/page?page=1&page_size=10
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_qqnews_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)


@qqnews_bp.route("/hot-qa/page", methods=["GET"])
def get_qqnews_hotquestion_page():
    """
    获取腾讯新闻热问分页数据

    测试地址：http://127.0.0.1:5000/qqnews/hot-qa/page?page=1&page_size=10
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_qqnews_hotquestion_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)

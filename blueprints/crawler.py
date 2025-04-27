from flask import Blueprint, request
from flask_cors import CORS
from services.zhihu import get_zhihu_hotspot_from_db, get_zhihu_hotspot_from_db_page
from services.sspai import get_sspai_hotspot_from_db
from services.sspai import get_sspai_recommendspots_from_db
from services.xfz import get_xfz_hotspot_from_db
from services.xfz import get_xfz_newspot_from_db
from blueprints.utils import response_error, response_success, is_page_out_of_bounds

crawler_bp = Blueprint("crawler", __name__, url_prefix="/crawler")

CORS(crawler_bp, resources={r"/*": {"origins": ["http://localhost"], "methods": ["GET"]}})

@crawler_bp.route("/zhihu", methods=["GET"])
def get_zhihu_hotspot():
    """
    获取知乎热榜数据
    """
    # 调用服务层函数获取数据
    result = get_zhihu_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)

@crawler_bp.route("/zhihu/page", methods=["GET"])
def get_zhihu_hotspot_page():
    """
    获取知乎热榜数据
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_zhihu_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]] 
    result["items"] = hotspots
    return response_success(result)

@crawler_bp.route("/sspai", methods=["GET"])
def get_sspai_hotspot():
    """
    获取少数派最新数据
    """
    # 调用服务层函数获取数据
    result = get_sspai_hotspot_from_db()
    result = get_sspai_recommendspots_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)
@crawler_bp.route("/xfz", methods=["GET"])
def get_xfz_hotspot():
    """
    获取小饭桌最新数据
    """
    # 调用服务层函数获取数据
    result = get_xfz_hotspot_from_db()
    result = get_xfz_newspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)

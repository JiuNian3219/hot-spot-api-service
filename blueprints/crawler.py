from flask import Blueprint, jsonify, request
from services.zhihu import get_zhihu_hotspot_from_db, get_zhihu_hotspot_from_db_page

crawler_bp = Blueprint("crawler", __name__, url_prefix="/crawler")

@crawler_bp.route("/zhihu", methods=["GET"])
def get_zhihu_hotspot():
    """
    获取知乎热榜数据
    """
    # 调用服务层函数获取数据
    data = get_zhihu_hotspot_from_db()
    return jsonify({
        "success": True,
        "message": "",
        "data": [ hotspot.to_dict() for hotspot in data]
    })

@crawler_bp.route("/zhihu/page", methods=["GET"])
def get_zhihu_hotspot_page():
    """
    获取知乎热榜数据
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))

    # 调用服务层函数获取数据
    data = get_zhihu_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in data["items"]] 
    data["items"] = hotspots
    return jsonify({
        "success": True,
        "message": "",
        "data": data
    })

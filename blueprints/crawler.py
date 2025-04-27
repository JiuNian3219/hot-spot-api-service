from flask import Blueprint, request
from flask_cors import CORS
from services.zhihu import get_zhihu_hotspot_from_db, get_zhihu_hotspot_from_db_page
from services.fxbaogao import (
    get_daily_fxbaogao_hotspot_from_db,
    get_weekly_fxbaogao_hotspot_from_db,
    get_monthly_fxbaogao_hotspot_from_db,
)
from services.thepaper import (
    get_thepaper_hotspot_from_db,
    get_thepaper_hotspot_from_db_page,
)
from services.dongchedi import get_dongchedi_hotspot_from_db
from services.qqnews import (
    get_qqnews_top_from_db,
    get_qqnews_hotspot_from_db,
    get_qqnews_hotquestion_from_db,
    get_qqnews_hotspot_from_db_page,
    get_qqnews_hotquestion_from_db_page,
)
from services.sspai import (
    get_latest_sspai_hotspot_from_db,
    get_recommend_sspai_hotspot_from_db,
    get_latest_sspai_hotspot_from_db_page,
    get_recommend_sspai_hotspot_from_db_page,
)
from services.xfz import (
    get_hot_xfz_hotspot_from_db,
    get_latest_xfz_hotspot_from_db,
    get_xfz_hotspot_from_db_page,
    get_latest_xfz_hotspot_from_db_page,
)
from blueprints.utils import response_error, response_success, is_page_out_of_bounds

crawler_bp = Blueprint("crawler", __name__, url_prefix="/crawler")

CORS(
    crawler_bp, resources={r"/*": {"origins": ["http://localhost"], "methods": ["GET"]}}
)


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


@crawler_bp.route("/fxbaogao/daily", methods=["GET"])
def get_fxbaogao_hotspot_day():
    """
    获取发现报告日榜数据
    """
    # 调用服务层函数获取数据
    result = get_daily_fxbaogao_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/fxbaogao/weekly", methods=["GET"])
def get_fxbaogao_hotspot_week():
    """
    获取发现报告周榜数据
    """
    # 调用服务层函数获取数据
    result = get_weekly_fxbaogao_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/fxbaogao/monthly", methods=["GET"])
def get_fxbaogao_hotspot_month():
    """
    获取发现报告月榜数据
    """
    # 调用服务层函数获取数据
    result = get_monthly_fxbaogao_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/thepaper", methods=["GET"])
def get_thepaper_hotspot():
    """
    获取澎湃新闻热榜数据
    """
    # 调用服务层函数获取数据
    result = get_thepaper_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/thepaper/page", methods=["GET"])
def get_thepaper_hotspot_page():
    """
    获取澎湃新闻热榜数据
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_thepaper_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)


@crawler_bp.route("/dongchedi", methods=["GET"])
def get_dongchedi_hotspot():
    """
    获取懂车帝热搜数据
    """
    # 调用服务层函数获取数据
    result = get_dongchedi_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/qqnews/top", methods=["GET"])
def get_qqnews_top():
    """
    获取腾讯新闻置顶数据
    """
    # 调用服务层函数获取数据
    result = get_qqnews_top_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/qqnews/hot", methods=["GET"])
def get_qqnews_hotspot():
    """
    获取腾讯新闻热点数据
    """
    # 调用服务层函数获取数据
    result = get_qqnews_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/qqnews/hot-qa", methods=["GET"])
def get_qqnews_hotquestion():
    """
    获取腾讯新闻热问数据
    """
    # 调用服务层函数获取数据
    result = get_qqnews_hotquestion_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)


@crawler_bp.route("/qqnews/hot/page", methods=["GET"])
def get_qqnews_hotspot_page():
    """
    获取腾讯新闻热点分页数据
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


@crawler_bp.route("/qqnews/hot-qa/page", methods=["GET"])
def get_qqnews_hotquestion_page():
    """
    获取腾讯新闻热问分页数据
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

@crawler_bp.route("/sspai/latest", methods=["GET"])
def get_sspai_hotspot():
    """
    获取少数派最新数据
    """
    # 调用服务层函数获取数据
    result = get_latest_sspai_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)

@crawler_bp.route("/sspai/recommend", methods=["GET"])
def get_recommend_sspai_hotspot():
    """
    获取少数派推荐数据
    """
    # 调用服务层函数获取数据
    result = get_recommend_sspai_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)

@crawler_bp.route("/sspai/latest/page", methods=["GET"])
def get_sspai_hotspot_page():
    """
    获取少数派最新分页数据
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_latest_sspai_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)

@crawler_bp.route("/sspai/recommend/page", methods=["GET"])
def get_recommend_sspai_hotspot_page():
    """
    获取少数派推荐分页数据
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_recommend_sspai_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)

@crawler_bp.route("/xfz/hot", methods=["GET"])
def get_xfz_hotspot():
    """
    获取小饭桌的热点数据
    """
    # 调用服务层函数获取数据
    result = get_hot_xfz_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)

@crawler_bp.route("/xfz/latest", methods=["GET"])
def get_latest_xfz_hotspot():
    """
    获取小饭桌的最新资讯数据
    """
    # 调用服务层函数获取数据
    result = get_latest_xfz_hotspot_from_db()
    result = [hotspot.to_dict() for hotspot in result]
    return response_success(result)

@crawler_bp.route("/xfz/hot/page", methods=["GET"])
def get_xfz_hotspot_page():
    """
    获取小饭桌热点分页数据
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_xfz_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)

@crawler_bp.route("/xfz/latest/page", methods=["GET"])
def get_latest_xfz_hotspot_page():
    """
    获取小饭桌最新资讯分页数据
    """
    # 获取请求参数
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    if is_page_out_of_bounds(page, page_size):
        return response_error("page 或 page_size 不合理")

    # 调用服务层函数获取数据
    result = get_latest_xfz_hotspot_from_db_page(page, page_size)
    hotspots = [hotspot.to_dict() for hotspot in result["items"]]
    result["items"] = hotspots
    return response_success(result)
import traceback
from models.hotspot import Hotspot
from extensions import db
from services.platform_crawl_manager import (
    get_platform_latest_crawl_at,
    set_platform_latest_crawl_at,
)
from services.constants import PLATFORM_CONFIG
from services.utils import extract_hotspot_db_fields
from crawlers.qqnews import get_hot_news_from_qqnews
from crawlers.qqnews import get_hot_qa_from_qqnews


def fetch_qqnews_spot_to_db(crawl_at) -> None:
    """抓取腾讯新闻置顶，热点,热问数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取腾讯新闻置顶，热点数据
        hot_gov_search, hot_spot_list = get_hot_news_from_qqnews()

        new_hot_questions = []
        # 遍历置顶数据，提取并存入数据库
        for question in hot_gov_search:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["腾讯新闻"]["id"]
            data["section"] = PLATFORM_CONFIG["腾讯新闻"]["sections"]["置顶"]
            data["crawl_at"] = crawl_at
            new_hot_questions.append(data)
        
        # 获取腾讯新闻热点数据
        new_hot_spot_list = []
        # 遍历热点数据，提取并存入数据库
        for question in hot_spot_list:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["腾讯新闻"]["id"]
            data["section"] = PLATFORM_CONFIG["腾讯新闻"]["sections"]["热点"]
            data["crawl_at"] = crawl_at
            new_hot_spot_list.append(data)

        # 获取腾讯新闻热问数据
        hot_search = get_hot_qa_from_qqnews()

        new_hot_search = []
        # 遍历热问数据，提取并存入数据库
        for question in hot_search:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["腾讯新闻"]["id"]
            data["section"] = PLATFORM_CONFIG["腾讯新闻"]["sections"]["置顶"]
            data["crawl_at"] = crawl_at
            new_hot_search.append(data)

        # 批量插入数据到数据库
        if new_hot_questions:
            db.session.bulk_insert_mappings(Hotspot, new_hot_questions)
            db.session.commit()

        if new_hot_spot_list:
            db.session.bulk_insert_mappings(Hotspot, new_hot_spot_list)
            db.session.commit()

        if new_hot_search:
            db.session.bulk_insert_mappings(Hotspot, new_hot_search)
            db.session.commit()

        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("腾讯新闻", crawl_at)

        print("腾讯新闻数据抓取并存入数据库成功")

    except Exception as e:
        db.session.rollback()
        print("腾讯新闻数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_qqnews_top_from_db() -> list:
    """从数据库获取腾讯新闻置顶热点数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      热榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("腾讯新闻")

        # 从数据库获取置顶数据
        qqnews_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["腾讯新闻"]["id"],
            section=PLATFORM_CONFIG["腾讯新闻"]["sections"]["置顶"],
            crawl_at=latest_crawl_at,
        ).all()

        return qqnews_hotspots

    except Exception as e:
        print("从数据库中获取腾讯新闻置顶数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def get_qqnews_hotspot_from_db() -> list:
    """从数据库获取腾讯新闻热点数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      热榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("腾讯新闻")

        # 从数据库获取置顶数据
        qqnews_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["腾讯新闻"]["id"],
            section=PLATFORM_CONFIG["腾讯新闻"]["sections"]["热点"],
            crawl_at=latest_crawl_at,
        ).all()

        return qqnews_hotspots

    except Exception as e:
        print("从数据库中获取腾讯新闻热点数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e

def get_qqnews_hotquestion_from_db() -> list:
    """从数据库获取腾讯新闻热问数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("腾讯新闻")

        # 从数据库获取置顶数据
        qqnews_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["腾讯新闻"]["id"],
            section=PLATFORM_CONFIG["腾讯新闻"]["sections"]["热问"],
            crawl_at=latest_crawl_at,
        ).all()

        return qqnews_hotspots

    except Exception as e:
        print("从数据库中获取腾讯新闻热问数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e

def get_qqnews_hotspot_from_db_page(page: int, page_size: int) -> list:
    """从数据库获取腾讯新闻热点数据

    Parameters:
        page: 页码
        page_size: 每页大小

    Returns:
        数据列表
        {
            "pages": 总页数,
            "page": 当前页码,
            "per_page": 每页大小,
            "items": 热榜数据列表,
            "total": 总数据条数}
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("腾讯新闻")

        # 从数据库获取热榜数据，并根据order排序
        qqnews_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["腾讯新闻"]["id"],
            section=PLATFORM_CONFIG["腾讯新闻"]["sections"]["热点"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return {
          "pages": qqnews_hotspots.pages,
          "page": qqnews_hotspots.page,
          "per_page": qqnews_hotspots.per_page,
          "items": qqnews_hotspots.items,
          "total": qqnews_hotspots.total,
        }
    except Exception as e:
        print("从数据库中获取腾讯新闻热点数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def get_qqnews_hotquestion_from_db_page(page: int, page_size: int) -> list:
    """从数据库获取腾讯新闻热问数据

    Parameters:
        page: 页码
        page_size: 每页大小

    Returns:
        数据列表
        {
            "pages": 总页数,
            "page": 当前页码,
            "per_page": 每页大小,
            "items": 热榜数据列表,
            "total": 总数据条数}
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("腾讯新闻")

        # 从数据库获取热榜数据，并根据order排序
        qqnews_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["腾讯新闻"]["id"],
            section=PLATFORM_CONFIG["腾讯新闻"]["sections"]["热问"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return {
          "pages": qqnews_hotspots.pages,
          "page": qqnews_hotspots.page,
          "per_page": qqnews_hotspots.per_page,
          "items": qqnews_hotspots.items,
          "total": qqnews_hotspots.total,
        }
    except Exception as e:
        print("从数据库中获取知乎热榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
# services/baidutieba.py
import traceback
from models.hotspot import Hotspot
from extensions import db
from services.platform_crawl_manager import (
    get_platform_latest_crawl_at,
    set_platform_latest_crawl_at,
)
from services.constants import PLATFORM_CONFIG
from services.utils import format_paginated_result, prepare_hotspot_data
from crawlers.baidutieba import get_hot_topics_from_baidutieba

def fetch_baidutieba_hotspot_to_db(crawl_at) -> None:
    """抓取百度贴吧热点数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间
    """
    try:
        # 获取百度贴吧热议榜数据
        hot_topics = get_hot_topics_from_baidutieba()

        new_hot_topics = prepare_hotspot_data(hot_topics, "百度贴吧", "热议榜", crawl_at)

        # 批量插入数据到数据库
        if new_hot_topics:
            db.session.bulk_insert_mappings(Hotspot, new_hot_topics)
            db.session.commit()

        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("百度贴吧", crawl_at)

        print("百度贴吧热议榜数据抓取并存入数据库成功")

    except Exception as e:
        db.session.rollback()
        print("百度贴吧热议榜数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_baidutieba_hotspot_from_db() -> list:
    """从数据库获取百度贴吧热议榜数据

    Returns:
      热榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("百度贴吧")

        # 从数据库获取热榜数据
        tieba_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["百度贴吧"]["id"],
            section=PLATFORM_CONFIG["百度贴吧"]["sections"]["热议榜"],
            crawl_at=latest_crawl_at,
        ).all()

        return tieba_hotspots

    except Exception as e:
        print("从数据库中获取百度贴吧热议榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def get_baidutieba_hotspot_from_db_page(page: int, page_size: int) -> list:
    """从数据库获取百度贴吧热议榜数据（分页）

    Parameters:
        page: 页码
        page_size: 每页大小

    Returns:
        热榜数据列表
        {
            "pages": 总页数,
            "page": 当前页码,
            "per_page": 每页大小,
            "items": 热榜数据列表,
            "total": 总数据条数}
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("百度贴吧")

        # 从数据库获取热榜数据，并根据order排序
        tieba_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["百度贴吧"]["id"],
            section=PLATFORM_CONFIG["百度贴吧"]["sections"]["热议榜"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return format_paginated_result(tieba_hotspots)
        
    except Exception as e:
        print("从数据库中获取百度贴吧热议榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
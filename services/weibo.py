import traceback
from models.hotspot import Hotspot
from extensions import db
from services.platform_crawl_manager import (
    get_platform_latest_crawl_at,
    set_platform_latest_crawl_at,
)
from services.constants import PLATFORM_CONFIG
from services.utils import prepare_hotspot_data, format_paginated_result
from crawlers.weibo import get_hot_search_from_weibo


def fetch_weibo_hotspot_to_db(crawl_at) -> None:
    """抓取腾讯微博置顶，热搜数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取微博置顶，热搜数据
        hot_gov_search, hot_spot_list = get_hot_search_from_weibo()
        new_gov_search = prepare_hotspot_data(hot_gov_search, "微博", "置顶", crawl_at)
        
        # 获取微博热搜数据
        new_hot_spot_list = prepare_hotspot_data(hot_spot_list, "微博", "热搜", crawl_at)

        # 批量插入数据到数据库
        new_hot = [*new_gov_search, *new_hot_spot_list]
        if new_hot:
            db.session.bulk_insert_mappings(Hotspot, new_hot)
            db.session.commit()

        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("微博", crawl_at)

        print("微博数据抓取并存入数据库成功")

    except Exception as e:
        db.session.rollback()
        print("微博数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_weibo_top_from_db() -> list:
    """从数据库获取微博置顶数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      热榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("微博")

        # 从数据库获取置顶数据
        weibo_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["微博"]["id"],
            section=PLATFORM_CONFIG["微博"]["sections"]["置顶"],
            crawl_at=latest_crawl_at,
        ).all()

        return weibo_hotspots

    except Exception as e:
        print("从数据库中获取微博置顶数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def get_weibo_hotspot_from_db() -> list:
    """从数据库获取微博热搜数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      热榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("微博")

        # 从数据库获取数据
        weibo_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["微博"]["id"],
            section=PLATFORM_CONFIG["微博"]["sections"]["热搜"],
            crawl_at=latest_crawl_at,
        ).all()

        return weibo_hotspots

    except Exception as e:
        print("从数据库中获取微博热搜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_weibo_hotspot_from_db_page(page: int, page_size: int) -> list:
    """从数据库获取微博热搜数据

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
        latest_crawl_at = get_platform_latest_crawl_at("微博")

        # 从数据库获取热榜数据，并根据order排序
        weibo_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["微博"]["id"],
            section=PLATFORM_CONFIG["微博"]["sections"]["热搜"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return format_paginated_result(weibo_hotspots)

    except Exception as e:
        print("从数据库中获取微博热搜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
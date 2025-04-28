import traceback
from models.hotspot import Hotspot
from extensions import db
from services.platform_crawl_manager import (
    get_platform_latest_crawl_at,
    set_platform_latest_crawl_at,
)
from services.constants import PLATFORM_CONFIG
from services.utils import prepare_hotspot_data, format_paginated_result
from crawlers.xfz import get_articles_from_xfz


def fetch_xfz_hotspot_to_db(crawl_at) -> None:
    """抓取小饭桌热点数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取小饭桌热点数据
        hot_articles = get_articles_from_xfz("hot")
        latest_articles = get_articles_from_xfz("latest")

        new_hot_articles = prepare_hotspot_data(hot_articles, "小饭桌", "热点", crawl_at)

        new_latest_articles = prepare_hotspot_data(latest_articles, "小饭桌", "最新资讯", crawl_at)

        # 批量插入数据到数据库
        new_articles = [*new_hot_articles, *new_latest_articles]
        if new_articles:
            db.session.bulk_insert_mappings(Hotspot, new_articles)
            db.session.commit()

        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("小饭桌", crawl_at)

        print("小饭桌热榜数据抓取并存入数据库成功")

    except Exception as e:
        db.session.rollback()
        print("小饭桌热榜数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_hot_xfz_hotspot_from_db() -> list:
    """从数据库获取小饭桌热点榜数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      热点榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("小饭桌")

        # 从数据库获取热点数据
        xfz_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["小饭桌"]["id"],
            section=PLATFORM_CONFIG["小饭桌"]["sections"]["热点"],
            crawl_at=latest_crawl_at,
        ).all()

        return xfz_hotspots

    except Exception as e:
        print("从数据库中获取小饭桌热点数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e

def get_latest_xfz_hotspot_from_db() -> list:
    """从数据库获取小饭桌最新资讯数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      最新资讯数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("小饭桌")

        # 从数据库获取最新资讯数据
        xfz_newspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["小饭桌"]["id"],
            section=PLATFORM_CONFIG["小饭桌"]["sections"]["最新资讯"],
            crawl_at=latest_crawl_at,
        ).all()

        return xfz_newspots

    except Exception as e:
        print("从数据库中获取小饭桌最新资讯数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e

def get_xfz_hotspot_from_db_page(page: int, page_size: int) -> list:
    """从数据库获取小饭桌热点数据

    Parameters:
        page: 页码
        page_size: 每页大小

    Returns:
        最新数据列表
        {
            "pages": 总页数,
            "page": 当前页码,
            "per_page": 每页大小,
            "items": 热点数据列表,
            "total": 总数据条数}
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("小饭桌")

        # 从数据库获取热点数据，并根据order排序
        xfz_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["小饭桌"]["id"],
            section=PLATFORM_CONFIG["小饭桌"]["sections"]["热点"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return format_paginated_result(xfz_hotspots)

    except Exception as e:
        print("从数据库中获取少数派最新数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e

def get_latest_xfz_hotspot_from_db_page(page: int, page_size: int) -> list:
    """从数据库获取小饭桌最新资讯数据

    Parameters:
        page: 页码
        page_size: 每页大小

    Returns:
        最新数据列表
        {
            "pages": 总页数,
            "page": 当前页码,
            "per_page": 每页大小,
            "items": 最新资讯数据列表,
            "total": 总数据条数}
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("小饭桌")

        # 从数据库获取最新资讯数据，并根据order排序
        xfz_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["小饭桌"]["id"],
            section=PLATFORM_CONFIG["小饭桌"]["sections"]["最新资讯"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return format_paginated_result(xfz_hotspots)
    except Exception as e:
        print("从数据库中获取小饭桌最新资讯数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
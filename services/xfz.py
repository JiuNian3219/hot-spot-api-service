import traceback
from models.hotspot import Hotspot
from extensions import db
from services.platform_crawl_manager import (
    get_platform_latest_crawl_at,
    set_platform_latest_crawl_at,
)
from services.constants import PLATFORM_CONFIG
from services.utils import extract_hotspot_db_fields
from crawlers.xfz import get_articles_from_xfz


def fetch_xfz_hotspot_to_db(crawl_at) -> None:
    """抓取小饭桌热点数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取小饭桌热点数据
        hot_reports = get_articles_from_xfz("hot")
        latest_reports = get_articles_from_xfz("latest")

        new_hot_questions = []
        # 遍历热点数据，提取并存入数据库
        for question in hot_reports:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["小饭桌"]["id"]
            data["section"] = PLATFORM_CONFIG["小饭桌"]["sections"]["热点"]
            data["crawl_at"] = crawl_at
            new_hot_questions.append(data)

        new_latest_questions = []
        # 遍历热点数据，提取并存入数据库
        for question in latest_reports:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["小饭桌"]["id"]
            data["section"] = PLATFORM_CONFIG["小饭桌"]["sections"]["最新资讯"]
            data["crawl_at"] = crawl_at
            new_latest_questions.append(data)

        # 批量插入数据到数据库
        new_questions = [*new_hot_questions, *new_latest_questions]
        if new_questions:
            db.session.bulk_insert_mappings(Hotspot, new_questions)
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

        return {
          "pages": xfz_hotspots.pages,
          "page": xfz_hotspots.page,
          "per_page": xfz_hotspots.per_page,
          "items": xfz_hotspots.items,
          "total": xfz_hotspots.total,
        }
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
        xfz_newspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["小饭桌"]["id"],
            section=PLATFORM_CONFIG["小饭桌"]["sections"]["最新资讯"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return {
          "pages": xfz_newspots.pages,
          "page": xfz_newspots.page,
          "per_page": xfz_newspots.per_page,
          "items": xfz_newspots.items,
          "total": xfz_newspots.total,
        }
    except Exception as e:
        print("从数据库中获取小饭桌最新资讯数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
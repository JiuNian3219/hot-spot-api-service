import traceback
from models.hotspot import Hotspot
from extensions import db
from services.platform_crawl_manager import (
    get_platform_latest_crawl_at,
    set_platform_latest_crawl_at,
)
from services.constants import PLATFORM_CONFIG
from services.utils import extract_hotspot_db_fields
from crawlers.sspai import get_hot_articles_from_sspai
from crawlers.sspai import get_recommended_articles_from_sspai

def fetch_sspai_hotspot_to_db(crawl_at) -> None:
    """抓取少数派最新数据，推荐数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取少数派最新数据
        articles = get_hot_articles_from_sspai()
        new_hot_questions = []
        # 遍历最新数据，提取并存入数据库
        for question in articles:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["少数派"]["id"]
            data["section"] = PLATFORM_CONFIG["少数派"]["sections"]["最新"]
            data["crawl_at"] = crawl_at
            new_hot_questions.append(data)

        articles = get_recommended_articles_from_sspai()
        new_re_questions = []
        # 遍历推荐榜数据，提取并存入数据库
        for question in articles:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["少数派"]["id"]
            data["section"] = PLATFORM_CONFIG["少数派"]["sections"]["推荐"]
            data["crawl_at"] = crawl_at
            new_re_questions.append(data)
        # 批量插入数据到数据库
        new_questions = [*new_re_questions, *new_hot_questions]
        if new_re_questions or new_hot_questions:
            db.session.bulk_insert_mappings(Hotspot, new_questions)
            db.session.commit()
        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("少数派", crawl_at)

        print("少数派最新数据抓取并存入数据库成功")
        print("少数派推荐数据抓取并存入数据库成功")
    except Exception as e:
        db.session.rollback()
        print("少数派最新数据抓取并存入数据库失败:", e)
        print("少数派最新数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_sspai_hotspot_from_db() -> list:
    """从数据库获取少数派最新数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      最新数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("少数派")

        # 从数据库获取新榜数据
        sspai_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["少数派"]["id"],
            section=PLATFORM_CONFIG["少数派"]["sections"]["最新"],
            crawl_at=latest_crawl_at,
        ).all()
        
        return sspai_hotspots

    except Exception as e:
        print("从数据库中获取少数派最新榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
def get_sspai_recommendspots_from_db() -> list:
    """从数据库获取少数派推荐数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      推荐数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("少数派")

        # 从数据库获取推荐数据
        sspai_recommendspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["少数派"]["id"],
            section=PLATFORM_CONFIG["少数派"]["sections"]["推荐"],
            crawl_at=latest_crawl_at,
        ).all()
        return sspai_recommendspots

    except Exception as e:
        print("从数据库中获取少数派推荐榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
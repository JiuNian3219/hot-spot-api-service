import traceback
from models.hotspot import Hotspot
from extensions import db
from services.platform_crawl_manager import (
    get_platform_latest_crawl_at,
    set_platform_latest_crawl_at,
)
from services.constants import PLATFORM_CONFIG
from services.utils import extract_hotspot_db_fields
from crawlers.fxbaogao import get_reports_from_fxbaogao


def fetch_fxbaogao_hotspot_to_db_day(crawl_at) -> None:
    """抓取发现报告热点数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取发现报告日榜数据
        hot_questions = get_reports_from_fxbaogao()

        new_hot_questions = []
        # 遍历日榜数据，提取并存入数据库
        for question in hot_questions:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["发现报告"]["id"]
            data["section_day"] = PLATFORM_CONFIG["发现报告"]["sections_day"]["日榜"]
            data["crawl_at"] = crawl_at
            new_hot_questions.append(data)

        # 批量插入数据到数据库
        if new_hot_questions:
            db.session.bulk_insert_mappings(Hotspot, new_hot_questions)
            db.session.commit()

        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("发现报告", crawl_at)

        print("发现报告热榜数据抓取并存入数据库成功")

    except Exception as e:
        db.session.rollback()
        print("发现报告日榜数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_fxbaogao_hotspot_from_db_day() -> list:
    """从数据库获取发现报告日榜数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      日榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("发现报告")

        # 从数据库获取日榜数据
        fxbaogao_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["发现报告"]["id"],
            section_day=PLATFORM_CONFIG["发现报告"]["sections_day"]["日榜"],
            crawl_at=latest_crawl_at,
        ).all()

        return fxbaogao_hotspots

    except Exception as e:
        print("从数据库中获取发现报告日榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def get_fxbaogao_hotspot_from_db_day_page(page: int, page_size: int) -> list:
    """从数据库获取发现报告日榜数据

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
        latest_crawl_at = get_platform_latest_crawl_at("发现报告")

        # 从数据库获取日榜数据，并根据order排序
        fxbaogao_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["发现报告"]["id"],
            section_day=PLATFORM_CONFIG["发现报告"]["sections_day"]["日榜"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return {
          "pages": fxbaogao_hotspots.pages,
          "page": fxbaogao_hotspots.page,
          "per_page": fxbaogao_hotspots.per_page,
          "items": fxbaogao_hotspots.items,
          "total": fxbaogao_hotspots.total,
        }
    except Exception as e:
        print("从数据库中获取发现报告日榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def fetch_fxbaogao_hotspot_to_db_week(crawl_at) -> None:
    """抓取发现报告热点数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取发现报告周榜数据
        hot_questions = get_reports_from_fxbaogao()

        new_hot_questions = []
        # 遍历周榜数据，提取并存入数据库
        for question in hot_questions:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["发现报告"]["id"]
            data["section_week"] = PLATFORM_CONFIG["发现报告"]["sections_week"]["周榜"]
            data["crawl_at"] = crawl_at
            new_hot_questions.append(data)

        # 批量插入数据到数据库
        if new_hot_questions:
            db.session.bulk_insert_mappings(Hotspot, new_hot_questions)
            db.session.commit()

        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("发现报告", crawl_at)

        print("发现报告日榜数据抓取并存入数据库成功")

    except Exception as e:
        db.session.rollback()
        print("发现报告日榜数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_fxbaogao_hotspot_from_db_week() -> list:
    """从数据库获取发现报告周榜数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      热榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("发现报告")

        # 从数据库获取周榜数据
        fxbaogao_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["发现报告"]["id"],
            sections_week=PLATFORM_CONFIG["发现报告"]["sections_week"]["周榜"],
            crawl_at=latest_crawl_at,
        ).all()

        return fxbaogao_hotspots

    except Exception as e:
        print("从数据库中获取发现报告周榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def get_fxbaogao_hotspot_from_db_week_page(page: int, page_size: int) -> list:
    """从数据库获取发现报告周榜数据

    Parameters:
        page: 页码
        page_size: 每页大小

    Returns:
        周榜数据列表
        {
            "pages": 总页数,
            "page": 当前页码,
            "per_page": 每页大小,
            "items": 周榜数据列表,
            "total": 总数据条数}
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("发现报告")

        # 从数据库获取周榜数据，并根据order排序
        fxbaogao_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["发现报告"]["id"],
            sections_week=PLATFORM_CONFIG["发现报告"]["sections_week"]["周榜"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return {
          "pages": fxbaogao_hotspots.pages,
          "page": fxbaogao_hotspots.page,
          "per_page": fxbaogao_hotspots.per_page,
          "items": fxbaogao_hotspots.items,
          "total": fxbaogao_hotspots.total,
        }
    except Exception as e:
        print("从数据库中获取发现报告周榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def fetch_fxbaogao_hotspot_to_db_month(crawl_at) -> None:
    """抓取发现报告热点数据并存入数据库

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    """
    try:
        # 获取发现报告月榜数据
        hot_questions = get_reports_from_fxbaogao()

        new_hot_questions = []
        # 遍历月榜数据，提取并存入数据库
        for question in hot_questions:
            data = extract_hotspot_db_fields(question)
            data["platform"] = PLATFORM_CONFIG["发现报告"]["id"]
            data["section_month"] = PLATFORM_CONFIG["发现报告"]["sections_month"]["月榜"]
            data["crawl_at"] = crawl_at
            new_hot_questions.append(data)

        # 批量插入数据到数据库
        if new_hot_questions:
            db.session.bulk_insert_mappings(Hotspot, new_hot_questions)
            db.session.commit()

        # 更新平台最新抓取时间
        set_platform_latest_crawl_at("发现报告", crawl_at)

        print("发现报告月榜数据抓取并存入数据库成功")

    except Exception as e:
        db.session.rollback()
        print("发现报告月榜数据抓取并存入数据库失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e


def get_fxbaogao_hotspot_from_db_month() -> list:
    """从数据库获取发现报告月榜数据

    Parameters:
      crawl_at: 时间戳，用于记录抓取时间

    Returns:
      热榜数据列表
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("发现报告")

        # 从数据库获取月榜数据
        fxbaogao_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["发现报告"]["id"],
            section_week=PLATFORM_CONFIG["发现报告"]["sections_month"]["月榜"],
            crawl_at=latest_crawl_at,
        ).all()

        return fxbaogao_hotspots

    except Exception as e:
        print("从数据库中获取发现报告月榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
    
def get_fxbaogao_hotspot_from_db_month_page(page: int, page_size: int) -> list:
    """从数据库获取发现报告月榜数据

    Parameters:
        page: 页码
        page_size: 每页大小

    Returns:
        月榜数据列表
        {
            "pages": 总页数,
            "page": 当前页码,
            "per_page": 每页大小,
            "items": 热榜数据列表,
            "total": 总数据条数}
    """
    try:
        # 获取最新抓取时间
        latest_crawl_at = get_platform_latest_crawl_at("发现报告")

        # 从数据库获取月榜数据，并根据order排序
        fxbaogao_hotspots = Hotspot.query.filter_by(
            platform=PLATFORM_CONFIG["发现报告"]["id"],
            section=PLATFORM_CONFIG["发现报告"]["sections_month"]["月榜"],
            crawl_at=latest_crawl_at,
        ).order_by(Hotspot.order).paginate(page=page, per_page=page_size)

        return {
          "pages": fxbaogao_hotspots.pages,
          "page": fxbaogao_hotspots.page,
          "per_page": fxbaogao_hotspots.per_page,
          "items": fxbaogao_hotspots.items,
          "total": fxbaogao_hotspots.total,
        }
    except Exception as e:
        print("从数据库中获取发现报告月榜数据失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise e
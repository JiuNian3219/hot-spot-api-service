from extensions import db
from services.constants import HOTSPOTS_TABLE_BASE_FIELDS

def extract_hotspot_db_fields(data: dict) -> dict:
    """
    提取热点数据的基础数据库字段

    Parameters:
        data: 原始数据字典

    Returns:
        提取后的数据字典
    """
    new_data = {}
    for filed in HOTSPOTS_TABLE_BASE_FIELDS:
        if filed in data:
            new_data[filed] = data[filed]
    new_data["extra_content"] = {}
    for filed in data:
        if filed not in HOTSPOTS_TABLE_BASE_FIELDS:
            new_data["extra_content"][filed] = data[filed]
    return new_data
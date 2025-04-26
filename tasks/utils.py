def import_func(func_path):
    """动态导入函数

    Parameters:
    func_path (str): 函数路径，格式为 "module_name.function_name"
    """

    module_name, func_name = func_path.rsplit(".", 1)
    module = __import__(module_name, fromlist=[func_name])
    return getattr(module, func_name)


# 将时间转化为秒
def convert_time_to_seconds(time: dict) -> int:
    """将时间转换为秒数

    Parameters:
        time: 时间字典，包含日、时、分、秒

    Returns:
        秒数
    """
    days = time.get("days", 0)
    hours = time.get("hours", 0)
    minutes = time.get("minutes", 0)
    seconds = time.get("seconds", 0)
    return days * 86400 + hours * 3600 + minutes * 60 + seconds

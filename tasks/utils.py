def import_func(func_path):
    """动态导入函数

    Parameters:
    func_path (str): 函数路径，格式为 "module_name.function_name"
    """

    module_name, func_name = func_path.rsplit(".", 1)
    module = __import__(module_name, fromlist=[func_name])
    return getattr(module, func_name)
from flask import jsonify
import secrets

def response_success(data):
    """成功响应格式化函数

    Parameters:
        data: 响应数据

    Returns:
        格式化后的响应数据
    """
    return jsonify({
        "success": True,
        "message": "",
        "data": data
    })

def response_error(message):
    """错误响应格式化函数

    Parameters:
        message: 错误信息
        code: 错误码

    Returns:
        格式化后的响应数据
    """
    return jsonify({
        "success": False,
        "message": message,
        "data": None
    })

def is_page_out_of_bounds(page: int, page_size: int) -> bool:
    """判断分页是否合理"""
    if page < 1 or page_size < 1:
        return True
    return False

def generate_verification_code(length=4) -> str:
    """生成指定长度的随机数字验证码
    
    Parameters:
        length: 验证码长度，默认为4位
        
    Returns:
        str: 生成的数字验证码
    """
    return ''.join(secrets.choice('0123456789') for _ in range(length))
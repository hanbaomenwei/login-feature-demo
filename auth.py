def authenticate_user(username: str, password: str) -> bool:
    """验证用户凭证是否有效
    
    Args:
        username: 用户名字符串
        password: 密码字符串
        
    Returns:
        bool: 验证成功返回True，否则返回False
    """
    return username == "admin" and password == "123456"

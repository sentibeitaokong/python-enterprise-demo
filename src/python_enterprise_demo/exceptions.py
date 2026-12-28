class AppError(Exception):
    """项目所有业务异常的统一基类。"""


class UserNotFoundError(AppError):
    """用户不存在时抛出。"""


class DuplicateUserError(AppError):
    """重复创建同一用户时抛出。"""

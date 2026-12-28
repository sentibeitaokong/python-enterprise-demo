import logging

from python_enterprise_demo.exceptions import DuplicateUserError, UserNotFoundError
from python_enterprise_demo.models import User
from python_enterprise_demo.repositories import UserRepository

logger = logging.getLogger(__name__)


class UserService:
    """用户核心业务层：只关心业务规则，不关心日志怎么配、数据存哪里。"""

    def __init__(self, repo: UserRepository) -> None:
        self._repo = repo

    def register(self, uid: int, name: str, role: str = "member") -> User:
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("用户名不能为空")
        if self._repo.get(uid) is not None:
            raise DuplicateUserError(f"用户 uid={uid} 已存在")

        user = User(uid=uid, name=clean_name, role=role)
        self._repo.save(user)
        logger.info("注册新用户成功: uid=%s, role=%s", user.uid, user.role)
        return user

    def get_user(self, uid: int) -> User:
        logger.debug("查询用户: uid=%s", uid)
        user = self._repo.get(uid)
        if user is None:
            logger.warning("查询失败，用户不存在: uid=%s", uid)
            raise UserNotFoundError(f"用户 uid={uid} 不存在")
        return user

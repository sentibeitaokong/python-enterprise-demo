from typing import Protocol

from python_enterprise_demo.models import User


class UserRepository(Protocol):
    """存储层协议：业务层只依赖协议，未来换 Postgres/Redis 时业务代码零改动。"""

    def save(self, user: User) -> None: ...
    def get(self, uid: int) -> User | None: ...


class InMemoryUserRepository:
    """内存字典实现（无需继承 Protocol，方法签名匹配即自动满足）。"""

    def __init__(self) -> None:
        self._store: dict[int, User] = {}

    def save(self, user: User) -> None:
        self._store[user.uid] = user

    def get(self, uid: int) -> User | None:
        return self._store.get(uid)

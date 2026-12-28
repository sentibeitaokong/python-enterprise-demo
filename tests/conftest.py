import pytest

from python_enterprise_demo.repositories import InMemoryUserRepository
from python_enterprise_demo.services.user_service import UserService


@pytest.fixture
def user_service() -> UserService:
    """每个测试用例都会自动获得一套全新的内存仓库和服务实例，绝对互不污染。"""
    return UserService(InMemoryUserRepository())

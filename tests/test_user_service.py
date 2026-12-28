import logging

import pytest

from python_enterprise_demo.exceptions import DuplicateUserError, UserNotFoundError
from python_enterprise_demo.services.user_service import UserService


def test_register_and_get_user(user_service: UserService) -> None:
    created = user_service.register(1, "  Alice  ", role="admin")
    assert created.name == "Alice"
    assert created.role == "admin"

    fetched = user_service.get_user(1)
    assert fetched == created


def test_register_duplicate_uid_raises(user_service: UserService) -> None:
    user_service.register(1, "Alice")
    with pytest.raises(DuplicateUserError, match="uid=1"):
        user_service.register(1, "Bob")


# 参数化测试：一次性批量测试 3 种非法空白用户名
@pytest.mark.parametrize("bad_name", ["", "   ", "\t\n"])
def test_register_blank_name_raises(user_service: UserService, bad_name: str) -> None:
    with pytest.raises(ValueError, match="不能为空"):
        user_service.register(2, bad_name)


def test_get_missing_user_logs_warning_and_raises(
    user_service: UserService,
    caplog: pytest.LogCaptureFixture,
) -> None:
    with (
        caplog.at_level(logging.WARNING),
        pytest.raises(UserNotFoundError, match="uid=999"),
    ):
        user_service.get_user(999)

    assert "uid=999" in caplog.text

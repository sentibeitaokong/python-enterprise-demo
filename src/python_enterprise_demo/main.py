import logging

from python_enterprise_demo.core.config import AppEnv, get_settings
from python_enterprise_demo.core.logging import setup_logging
from python_enterprise_demo.exceptions import AppError
from python_enterprise_demo.repositories import InMemoryUserRepository
from python_enterprise_demo.services.user_service import UserService

logger = logging.getLogger(__name__)


def main() -> None:
    # 1. 最早加载强类型配置 & 初始化全局日志
    settings = get_settings()
    setup_logging(
        log_level=settings.log_level,
        app_debug=(settings.app_env == AppEnv.DEV),
    )
    logger.info("启动 %s (env=%s)", settings.app_name, settings.app_env)

    # 2. 组装依赖（把具体存储实现注入到业务服务）
    repo = InMemoryUserRepository()
    service = UserService(repo)

    # 3. 模拟正常业务 & 异常捕获
    service.register(1, "  Alice  ", role="admin")
    alice = service.get_user(1)
    logger.info("获取用户成功: %s", alice)

    try:
        service.get_user(999)
    except AppError as exc:
        logger.error("捕获业务异常: %s", exc)


if __name__ == "__main__":
    main()

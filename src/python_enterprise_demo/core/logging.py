import logging.config


def setup_logging(log_level: str = "INFO", *, app_debug: bool = False) -> None:
    """使用 dictConfig 统一配置全应用日志，在程序入口仅调用一次。"""
    normalized_level = log_level.upper()

    config = {
        "version": 1,
        # 必写：防止禁用在 setup_logging 之前已被 import 的模块 logger
        "disable_existing_loggers": False,
        "formatters": {
            "standard": {
                "format": "%(asctime)s [%(levelname)-7s] %(name)s:%(lineno)d - %(message)s",
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "standard",
                "stream": "ext://sys.stdout",
            },
        },
        "root": {
            "level": normalized_level,
            "handlers": ["console"],
        },
        "loggers": {
            # 本项目命名空间：开发环境可放开 DEBUG
            "python_enterprise_demo": {
                "level": "DEBUG" if app_debug else normalized_level,
                "propagate": True,
            },
            # 嘈杂第三方库统一降噪
            "httpx": {"level": "WARNING"},
            "urllib3": {"level": "WARNING"},
        },
    }
    logging.config.dictConfig(config)

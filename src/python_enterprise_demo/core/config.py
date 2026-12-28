from enum import StrEnum
from functools import lru_cache

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppEnv(StrEnum):
    DEV = "dev"
    TEST = "test"
    PROD = "prod"


class Settings(BaseSettings):
    """强类型配置中心：优先级 环境变量 > .env 文件 > 代码默认值。"""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # 忽略 .env 中未声明的多余字段
    )
    app_name: str = "enterprise-demo"
    app_env: AppEnv = AppEnv.DEV
    log_level: str = "INFO"
    api_key: SecretStr = SecretStr("replace-with-your-secret-key")
    max_retries: int = Field(default=3, ge=1, le=10)  # 限制必须在 1~10 之间

    @model_validator(mode="after")
    def validate_prod_secrets(self) -> "Settings":
        """生产环境强校验：没改默认密钥直接拒绝启动，防线上事故！"""
        if (
            self.app_env == AppEnv.PROD
            and self.api_key.get_secret_value() == "replace-with-your-secret-key"
        ):
            raise ValueError("生产环境必须配置真实的 API_KEY！")
        return self


@lru_cache
def get_settings() -> Settings:
    """单例缓存配置，避免反复读磁盘；单元测试里可用 get_settings.cache_clear() 重置。"""

    return Settings()

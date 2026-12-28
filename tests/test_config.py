import pytest
from pydantic import ValidationError

from python_enterprise_demo.core.config import AppEnv, Settings, get_settings


def test_prod_rejects_default_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    # 环境变量优先级高于 .env，且 monkeypatch 跑完测试会自动恢复原环境
    monkeypatch.setenv("APP_ENV", "prod")
    monkeypatch.setenv("API_KEY", "replace-with-your-secret-key")
    get_settings.cache_clear()

    with pytest.raises(ValidationError, match="生产环境必须配置真实的 API_KEY"):
        Settings()


def test_prod_accepts_real_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "prod")
    monkeypatch.setenv("API_KEY", "sk-prod-real-secret")
    get_settings.cache_clear()

    settings = get_settings()
    assert settings.app_env == AppEnv.PROD
    assert settings.api_key.get_secret_value() == "sk-prod-real-secret"
    get_settings.cache_clear()

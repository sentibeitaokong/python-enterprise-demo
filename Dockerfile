# ---------- 阶段 1：构建依赖与项目 ----------
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS builder

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

# 1. 先只拷锁文件和声明文件并安装第三方依赖（利用 Docker 层缓存，改业务代码不用重装依赖！）
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project --no-dev

# 2. 再拷贝源码和 README，安装项目本身（同样不装 dev 组里的 pytest/ruff/pyright）
COPY README.md ./
COPY src ./src
RUN uv sync --frozen --no-dev

# ---------- 阶段 2：极简安全运行时镜像 ----------
FROM python:3.12-slim-bookworm AS runtime

# 安全规范：创建普通用户，绝不以 root 跑线上服务
RUN useradd --create-home appuser
WORKDIR /app

# 只拷贝构建好的虚拟环境，不包含 uv 和构建缓存
COPY --from=builder --chown=appuser:appuser /app/.venv /app/.venv

ENV PATH="/app/.venv/bin:$PATH"
USER appuser

CMD ["python-enterprise-demo"]
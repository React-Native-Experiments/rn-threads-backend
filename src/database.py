from tortoise import Tortoise

from src.config import settings

TORTOISE_ORM = {
    "connections": {
        "default": "sqlite://db.sqlite3",
    },
    "apps": {
        "models": {
            "models": ["src.user.models", "aerich.models"],
            "default_connection": "default",
        },
    },
}

_ctx = None


async def init_db() -> None:
    global _ctx
    _ctx = await Tortoise.init(config=TORTOISE_ORM, _enable_global_fallback=True)
    await _ctx.__aenter__()

    if settings.env == "development":
        await Tortoise.generate_schemas(safe=True)


async def close_db() -> None:
    global _ctx
    if _ctx:
        await _ctx.__aexit__(None, None, None)
        _ctx = None

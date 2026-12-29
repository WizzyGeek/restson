from fastapi import FastAPI
from .config import make_router, read_config


def make_app():
    config = read_config()
    app = FastAPI(
        title=config.get("@title", f"restson"),
        summary=config.get("@summary", "Arbitray json data over rest"),
        description=config.get("@description", ""),
    )

    router_conf = config["def"]
    if not isinstance(router_conf, list):
        router_conf = [router_conf]

    for conf in router_conf:
        router = make_router(conf)
        app.include_router(router)

    return app

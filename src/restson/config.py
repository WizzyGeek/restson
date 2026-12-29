from fastapi import APIRouter

from .utils import read_json, config_path
from .handler import make_handler


def read_config():
    return read_json(config_path())


def make_router(config):
    router = APIRouter(
        prefix=config.get("prefix", ""),
        tags=config.get("tags"),
        include_in_schema=config.get("include_in_schema", True),
    )

    for prefix, conf in config.get("routes", {}).items():
        try:
            router.add_api_route(
                prefix,
                make_handler(conf),
                summary=conf.get("summary"),
                description=conf.get("description"),
                deprecated=conf.get("deprecated"),
                methods=["GET"],
                tags=conf.get("tags"),
                include_in_schema=conf.get("include_in_schema", True),
            )
        except Exception as err:
            raise Exception(
                f"Failed to make handler for {config.get('prefix', '') + prefix}"
            ) from err

    return router

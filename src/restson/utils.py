from contextlib import contextmanager
import json
import os
import pathlib
from functools import cache


@contextmanager
def open_file_path(path: pathlib.Path):
    if not path.exists():
        raise ValueError("Path does not exist")
    if not path.is_file():
        raise ValueError("Path is not a file")

    try:
        with path.open() as fp:
            yield fp
    except Exception as err:
        raise ValueError("Could not open the file") from err


@cache
def config_path():
    return pathlib.Path(
        os.environ.get("RESTSON_CONFIG", pathlib.Path.cwd() / "restson.json")
    )


def read_json(json_path: pathlib.Path) -> dict:
    try:
        with open_file_path(json_path) as fp:
            return json.load(fp)
    except Exception as err:
        raise ValueError(f"Couldn't read json at {json_path}") from err


def resolve_config_path(target_path: str | pathlib.Path) -> pathlib.Path:
    config_dir = config_path().expanduser().resolve().parent
    target = pathlib.Path(target_path).expanduser()
    return (config_dir / target).resolve()

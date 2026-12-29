from fastapi import HTTPException, Query
import jmespath
from jmespath.exceptions import JMESPathError

from .utils import read_json, resolve_config_path


def make_handler(conf):
    spath = conf.get("file")
    if spath is None or not isinstance(spath, str):
        raise TypeError("File path not provided")

    result = read_json(resolve_config_path(spath))

    def return_data(
        query: str | None = Query(
            None, max_length=256, description="Optional JMESPath expression"
        ),
        limit: int | None = Query(
            None, ge=1, le=1000, description="Slice size if result is an array"
        ),
        offset: int = Query(0, ge=0, description="Slice offset if result is an array"),
        meta: bool = Query(
            False, description="Return shape summary instead of payload"
        ),
    ):
        nonlocal result
        if query:
            try:
                result = jmespath.search(query, result)
            except JMESPathError as exc:
                raise HTTPException(status_code=400, detail=f"Invalid query: {exc}")

        if isinstance(result, list) and (offset > 0 or limit is not None):
            end = offset + limit if limit is not None else None
            result = result[offset:end]

        if meta:
            return {
                "type": type(result).__name__,
                "length": len(result)
                if isinstance(result, (list, dict, str))
                else None,
                "keys": list(result.keys())[:50] if isinstance(result, dict) else None,
            }

        return result

    return return_data

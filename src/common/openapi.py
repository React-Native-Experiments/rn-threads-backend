from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

ERROR_SCHEMA = {"type": "object", "properties": {"detail": {"type": "string"}}}


def with_error_response_schema(app: FastAPI):
    def openapi():
        if app.openapi_schema:
            return app.openapi_schema

        schema = get_openapi(title=app.title, version=app.version, routes=app.routes)

        for path in schema.get("paths", {}).values():
            for operation in path.values():
                for code, response in operation.get("responses", {}).items():
                    if int(code) in range(400, 500):
                        response["content"] = {"application/json": {"schema": ERROR_SCHEMA}}

        app.openapi_schema = schema
        return schema

    return openapi

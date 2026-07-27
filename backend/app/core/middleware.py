from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
import logging

class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID")
        if not request_id:
            request_id = self.generate_request_id()
        request.state.request_id = request_id
        response: Response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response

    def generate_request_id(self) -> str:
        import uuid
        return str(uuid.uuid4())

def add_middleware(app):
    app.add_middleware(RequestIDMiddleware)

# This file is intentionally left blank.
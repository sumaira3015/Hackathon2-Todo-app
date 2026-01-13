from fastapi import HTTPException
from pydantic import BaseModel
from typing import Any, Dict, Optional

class ErrorResponse(BaseModel):
    error: Dict[str, Any]

def create_error_response(code: str, message: str, details: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return {
        "error": {
            "code": code,
            "message": message,
            "details": details or {}
        }
    }

class ResourceNotFoundError(HTTPException):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(status_code=404, detail=create_error_response("NOT_FOUND", message))

class ValidationError(HTTPException):
    def __init__(self, message: str = "Validation error", details: Optional[Dict[str, Any]] = None):
        super().__init__(status_code=400, detail=create_error_response("VALIDATION_ERROR", message, details))

class ServerError(HTTPException):
    def __init__(self, message: str = "Internal server error"):
        super().__init__(status_code=500, detail=create_error_response("SERVER_ERROR", message))

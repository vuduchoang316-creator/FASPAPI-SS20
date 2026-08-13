from datetime import datetime

from fastapi import Request
from schemas.students import BaseResponse


def create_response(request:Request,status_code:str,message:str,data=None,errors=None):
    return BaseResponse(
        status_code=status_code,
        message=message,
        data=data,
        errors=errors,
        time_stamp=datetime.now().isoformat(),
        path=request.url.path
    )
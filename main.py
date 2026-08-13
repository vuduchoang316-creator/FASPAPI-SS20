from database import Base, engine
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from routers.students import router as student_router
from services.ressponse import create_response

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get('/')
def start():
    return {
        'message':"Start API"
    }

app.include_router(student_router)


@app.exception_handler(HTTPException)
def http_exception_handler(request:Request,exc:HTTPException):
    if isinstance(exc.detail,dict):
        message_tv = exc.detail.get("message")
        error = exc.detail.get("error")
    else:
        message_tv = 'Failed'
        error = str(exc.detail)
    response = create_response(
        request,
        exc.status_code,
        message=message_tv,
        errors = error
    )
    return JSONResponse(
        status_code=exc.status_code,
        content= response.model_dump()
    )

@app.exception_handler(Exception)
def global_exception_handler(request:Request,exc:Exception):
    response = create_response(
        request,
        status.HTTP_500_INTERNAL_SERVER_ERROR,
        "Hệ thống đang trục trặc",
        errors = str(exc)
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=response.model_dump()
    )

@app.exception_handler(RequestValidationError)
def validation_errors(request: Request, exc: RequestValidationError):
    response = create_response(
        request,
        status.HTTP_422_UNPROCESSABLE_CONTENT,
        "Lỗi: Dữ liệu đầu vào không hợp lệ hoặc sai định dạng quy định!", # Câu tiếng Việt chuẩn SRS
        error=f"ERR-VAL-422: Validation error at Request Body fields constraint layout. Details: {exc.errors()}"
    )
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=response.model_dump()
    )
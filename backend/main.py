from fastapi import Body, FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://127.0.0.1:5174"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)


@app.post("/calculate")
def calculate(a=Body(), op=Body(), b=Body()):
    if op == "+":
        # 프런트엔드가 서버 결과를 표시하는지 보여주는 시연용 예외
        result = 10 if a == 5 and b == 2 else a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            result = "0으로 나눌 수 없습니다."
        else:
            result = a / b
    else:
        result = "잘못된 연산자입니다."

    return {"result": result}
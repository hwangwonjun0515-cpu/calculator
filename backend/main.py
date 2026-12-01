import math
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, PlainTextResponse

PAGE = Path(__file__).resolve().parent.parent / "frontend" / "index.html"

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])


def parse_number(text):
    """문자열을 숫자로 바꿉니다. 올바른 숫자가 아니면 None을 반환합니다."""
    try:
        value = float(text)
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def format_number(value):
    """정수로 떨어지는 값은 소수점 없이 표시합니다."""
    if value.is_integer() and abs(value) < 1e16:
        return str(int(value))
    return str(value)


def calculate(a_text, op, b_text):
    """입력받은 문자열로 계산하고, 화면에 보여줄 문장을 반환합니다."""
    a = parse_number(a_text)
    b = parse_number(b_text)
    if a is None or b is None:
        return "올바른 숫자를 입력해 주세요."

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            return "0으로 나눌 수 없습니다."
        result = a / b
    else:
        return "연산자는 +, -, *, / 만 가능합니다."

    if not math.isfinite(result):
        return "결과가 너무 커서 계산할 수 없습니다."

    return f"결과: {format_number(a)} {op} {format_number(b)} = {format_number(result)}"


@app.get("/", response_class=HTMLResponse)
def home():
    return PAGE.read_text(encoding="utf-8")


@app.get("/calculate", response_class=PlainTextResponse)
def calculate_api(a: str = "", op: str = "", b: str = ""):
    return calculate(a, op, b)

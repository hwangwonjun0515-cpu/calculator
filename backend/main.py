import math
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

PAGE = Path(__file__).resolve().parent.parent / "frontend" / "index.html"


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


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)

        if url.path == "/":
            self.send(PAGE.read_text(encoding="utf-8"), "text/html")
        elif url.path == "/calculate":
            query = parse_qs(url.query)
            message = calculate(
                query.get("a", [""])[0],
                query.get("op", [""])[0],
                query.get("b", [""])[0],
            )
            self.send(message, "text/plain")
        else:
            self.send_error(404)

    def send(self, text, content_type):
        body = text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        # Live Server(5500번 포트)에서 연 페이지도 이 서버를 부를 수 있도록 허용
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), Handler)
    print("계산기 서버 실행 중: http://127.0.0.1:8000  (종료: Ctrl+C)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n서버를 종료합니다.")

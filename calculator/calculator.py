import math


def calculate(a, op, b):
    """두 숫자를 연산자에 따라 계산합니다."""
    if isinstance(a, bool) or isinstance(b, bool) or not all(
        isinstance(x, (int, float)) for x in (a, b)
    ):
        raise ValueError("숫자만 계산할 수 있습니다.")

    op = str(op).strip()

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            raise ValueError("0으로 나눌 수 없습니다.")
        try:
            result = a / b
        except OverflowError:
            raise ValueError("결과가 너무 커서 계산할 수 없습니다.")
    else:
        raise ValueError("연산자는 +, -, *, / 만 가능합니다.")

    if isinstance(result, float) and not math.isfinite(result):
        raise ValueError("결과가 너무 커서 계산할 수 없습니다.")
    return result

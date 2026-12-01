import math
import os
import sys

# 다른 폴더에서 실행해도 calculator 모듈을 찾을 수 있도록 경로 추가
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from calculator import calculate


def read_input(prompt):
    """입력을 받아 앞뒤 공백과 BOM을 제거합니다. 입력이 끝나면 None을 반환합니다."""
    try:
        return input(prompt).replace("﻿", "").strip()
    except EOFError:
        return None


def parse_number(text):
    """문자열을 유한한 숫자로 변환합니다. 실패하면 None을 반환합니다."""
    try:
        value = float(text)
    except ValueError:
        return None
    if not math.isfinite(value):
        return None
    return value


def format_number(value):
    """정수로 떨어지는 값은 소수점 없이 표시합니다."""
    if isinstance(value, float) and value.is_integer() and abs(value) < 1e16:
        return str(int(value))
    return str(value)


def main():
    print("=== 사칙연산 계산기 ===")

    while True:
        first = read_input("\n첫 번째 숫자 (종료: q): ")
        if first is None or first.lower() == "q":
            print("\n계산기를 종료합니다." if first is None else "계산기를 종료합니다.")
            break

        op = read_input("연산자 (+, -, *, /): ")
        if op is None:
            print("\n계산기를 종료합니다.")
            break

        second = read_input("두 번째 숫자: ")
        if second is None:
            print("\n계산기를 종료합니다.")
            break

        a = parse_number(first)
        b = parse_number(second)
        if a is None or b is None:
            print("올바른 숫자를 입력해 주세요.")
            continue

        try:
            result = calculate(a, op, b)
        except ValueError as error:
            print(error)
            continue

        print(f"결과: {format_number(a)} {op} {format_number(b)} = {format_number(result)}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n계산기를 종료합니다.")

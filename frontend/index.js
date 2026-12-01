const NUMBER_PATTERN = /^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/;

function parseNumber(text) {
    const trimmed = text.trim();
    if (!NUMBER_PATTERN.test(trimmed)) return null;
    const value = Number(trimmed);
    return Number.isFinite(value) ? value : null;
}

function calculate(aText, op, bText) {
    const a = parseNumber(aText);
    const b = parseNumber(bText);
    if (a === null || b === null) return "올바른 숫자를 입력해 주세요.";

    let result;
    if (op === "+") result = a + b;
    else if (op === "-") result = a - b;
    else if (op === "*") result = a * b;
    else if (op === "/") {
        if (b === 0) return "0으로 나눌 수 없습니다.";
        result = a / b;
    } else {
        return "연산자는 +, -, *, / 만 가능합니다.";
    }

    if (!Number.isFinite(result)) return "결과가 너무 커서 계산할 수 없습니다.";

    return `결과: ${a} ${op} ${b} = ${result}`;
}

document.getElementById("calculator").addEventListener("submit", (event) => {
    event.preventDefault();
    const form = event.target;
    document.getElementById("result").textContent = calculate(
        form.a.value,
        form.op.value,
        form.b.value
    );
});

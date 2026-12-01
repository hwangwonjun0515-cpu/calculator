document.getElementById("calculator").addEventListener("submit", async (event) => {
    event.preventDefault();
    const form = event.target;
    const result = document.getElementById("result");
    const params = new URLSearchParams({
        a: form.a.value,
        op: form.op.value,
        b: form.b.value,
    });

    try {
        const response = await fetch("http://127.0.0.1:8000/calculate?" + params);
        result.textContent = await response.text();
    } catch {
        result.textContent = "계산 서버가 꺼져 있습니다. 터미널에서 cd backend 후 python -B -m uvicorn main:app --port 8000 을 실행해 주세요.";
    }
});

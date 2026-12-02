const form = document.querySelector("form")!;
const a = document.querySelector<HTMLInputElement>("#a")!;
const op = document.querySelector<HTMLSelectElement>("#op")!;
const b = document.querySelector<HTMLInputElement>("#b")!;
const result = document.querySelector<HTMLOutputElement>("#result")!;

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  try {
    const response = await fetch("http://127.0.0.1:8000/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        a: a.valueAsNumber,
        op: op.value,
        b: b.valueAsNumber,
      }),
    });

    if (!response.ok) {
      result.value = "요청을 처리할 수 없습니다.";
      return;
    }

    const data = await response.json();
    result.value = String(data.result);
  } catch {
    result.value = "서버에 연결할 수 없습니다.";
  }
});
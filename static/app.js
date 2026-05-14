document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("subscribe-form");
  const status = document.getElementById("status");

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    status.textContent = "구독 요청을 처리 중입니다...";
    status.className = "status-message info";

    const email = document.getElementById("email").value.trim();
    try {
      const response = await fetch("/subscribe", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email }),
      });
      const result = await response.json();
      if (result.success) {
        status.textContent = result.message;
        status.className = "status-message success";
        form.reset();
      } else {
        status.textContent = result.message || "구독 중 문제가 발생했습니다.";
        status.className = "status-message error";
      }
    } catch (error) {
      status.textContent = "서버 연결에 실패했습니다. 앱이 실행 중인지 확인하세요.";
      status.className = "status-message error";
    }
  });
});

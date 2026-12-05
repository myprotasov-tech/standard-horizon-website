// Standard Horizon dealer application: same-origin API on Timeweb Cloud.
const DEALER_API_ENDPOINT = "/api/lead";
const form = document.getElementById("application-form");
const status = document.getElementById("form-status");

if (form && status) {
  let submitting = false;
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (submitting || !form.reportValidity()) return;

    const button = form.querySelector('button[type="submit"]');
    const fd = new FormData(form);
    if (String(fd.get("website") || "").trim()) {
      // Honeypot: silently ignore automated submissions.
      status.textContent = "Ваша заявка принята.";
      return;
    }
    if (fd.get("consent") !== "on") {
      status.textContent = "Подтвердите согласие на обработку персональных данных.";
      return;
    }

    const payload = Object.fromEntries(
      ["name", "lastName", "company", "city", "phone", "email", "comment"]
        .map((key) => [key, String(fd.get(key) || "").trim()])
    );
    if (Object.values(payload).some((value) => !value)) {
      status.textContent = "Заполните все обязательные поля.";
      return;
    }

    submitting = true;
    if (button) button.disabled = true;
    status.textContent = "Отправляем заявку…";
    try {
      const response = await fetch(DEALER_API_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
        credentials: "same-origin"
      });
      const result = await response.json();
      if (!response.ok || result.success !== true) {
        throw new Error("Не удалось отправить заявку. Попробуйте позже.");
      }
      form.reset();
      status.textContent = "Ваша заявка на сотрудничество отправлена. Мы свяжемся с вами в ближайшее время.";
    } catch (error) {
      status.textContent = error.message || "Не удалось отправить заявку. Попробуйте позже.";
    } finally {
      submitting = false;
      if (button) button.disabled = false;
    }
  });
}

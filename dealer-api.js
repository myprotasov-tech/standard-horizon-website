// Endpoint is intentionally unset until the secure Worker and Bitrix24 secret are configured.
const DEALER_API_ENDPOINT = "";
const form = document.getElementById("application-form");
const status = document.getElementById("form-status");
if (form) form.addEventListener("submit", async (event) => {
 event.preventDefault();
 if (!DEALER_API_ENDPOINT) { status.textContent = "Отправка заявок временно недоступна. Настраивается подключение CRM."; return; }
 const button=form.querySelector('button[type="submit"]');
 const fd=new FormData(form);
 const payload=Object.fromEntries(["company","contact","phone","email","region","comment","website"].map(k=>[k,String(fd.get(k)||"")]));
 payload.consent=fd.get("consent")==="on";
 button.disabled=true;status.textContent="Отправляем заявку…";
 try {
  const response=await fetch(DEALER_API_ENDPOINT,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
  const result=await response.json();
  if(!response.ok||!result.ok)throw new Error("Не удалось отправить заявку. Попробуйте позже.");
  form.reset();status.textContent="Ваша заявка на сотрудничество отправлена. Мы свяжемся с вами в ближайшее время.";
 }catch(e){status.textContent=e.message||"Не удалось отправить заявку. Попробуйте позже."}
 finally{button.disabled=false}
});
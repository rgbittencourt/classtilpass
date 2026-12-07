(() => {
  "use strict";
  const started = Date.now();
  const title = document.getElementById("classclavis-access-title");
  const message = document.getElementById("classclavis-access-message");
  const params = new URLSearchParams(location.hash.replace(/^#/, ""));
  const apiBase = params.get("clavis");
  const grant = params.get("grant");
  if (location.hash) history.replaceState(null, "", `${location.pathname}${location.search}`);

  async function validate() {
    const endpoint = apiBase && grant ? "/acesso/trocar" : "/acesso/verificar";
    const body = apiBase && grant ? { apiBase, grant } : {};
    const response = await fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    const result = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(result.error || "access_denied");
    const remaining = Math.max(0, 900 - (Date.now() - started));
    await new Promise(resolve => setTimeout(resolve, remaining));
    location.replace("/");
  }

  validate().catch((error) => {
    console.warn("ClassTilpass: acesso recusado pelo ClassClavis", error.message);
    document.body.classList.add("classclavis-denied");
    title.textContent = "Abra o ClassTilpass pelo ClassAtrium";
    message.textContent = "O endereço direto não libera a adaptação de materiais. Entre pelo ClassAtrium para confirmar sua identidade e sua licença.";
    document.querySelector(".classclavis-spinner")?.remove();
  });
})();

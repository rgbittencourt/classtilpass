(() => {
  "use strict";

  const DB_NAME = "classtilpass-local";
  const STORE = "configuracao";
  const ROOT_KEY = "diretorio-pai";
  const OBJECTIVES_KEY = "objetivos-por-disciplina";
  const LAST_OBJECTIVE_KEY = "ultimo-objetivo";

  function openDatabase() {
    return new Promise((resolve, reject) => {
      const request = indexedDB.open(DB_NAME, 1);
      request.onupgradeneeded = () => request.result.createObjectStore(STORE);
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error);
    });
  }

  async function storedValue(key) {
    const db = await openDatabase();
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE, "readonly");
      const request = tx.objectStore(STORE).get(key);
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error);
    });
  }

  async function storeValue(key, value) {
    const db = await openDatabase();
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE, "readwrite");
      tx.objectStore(STORE).put(value, key);
      tx.oncomplete = resolve;
      tx.onerror = () => reject(tx.error);
    });
  }

  async function writableRoot(askPermission = false) {
    const parent = await storedValue(ROOT_KEY);
    if (!parent) return null;
    const options = { mode: "readwrite" };
    let permission = await parent.queryPermission(options);
    if (permission !== "granted" && askPermission) permission = await parent.requestPermission(options);
    if (permission !== "granted") return null;
    return parent.getDirectoryHandle("ClassTilpass", { create: true });
  }

  async function childDirectory(parent, name) {
    return parent.getDirectoryHandle(name, { create: true });
  }

  async function writeFile(directory, name, contents) {
    const handle = await directory.getFileHandle(name, { create: true });
    const writable = await handle.createWritable();
    await writable.write(contents);
    await writable.close();
  }

  async function readJsonFile(directory, name) {
    const handle = await directory.getFileHandle(name);
    return JSON.parse(await (await handle.getFile()).text());
  }

  async function downloadLocalFile(directory, name) {
    const handle = await directory.getFileHandle(name);
    const file = await handle.getFile();
    const url = URL.createObjectURL(file);
    const link = document.createElement("a");
    link.href = url;
    link.download = file.name;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function safeStem(name) {
    return name.replace(/\.[^.]+$/, "").normalize("NFD").replace(/[\u0300-\u036f]/g, "")
      .replace(/[^a-zA-Z0-9_-]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 48) || "material";
  }

  function newWorkId() {
    const bytes = crypto.getRandomValues(new Uint8Array(16));
    return Array.from(bytes, value => value.toString(16).padStart(2, "0")).join("");
  }

  function disciplineKey(value) {
    return (value || "").trim().toLocaleLowerCase("pt-BR") || "sem disciplina";
  }

  async function refreshObjectiveLibrary(form) {
    const selector = form.querySelector("[data-objective-library]");
    const discipline = form.querySelector("[data-discipline-field]");
    if (!selector) return;
    const library = await storedValue(OBJECTIVES_KEY) || {};
    const options = library[disciplineKey(discipline?.value)] || [];
    selector.replaceChildren(new Option(options.length ? "Selecione um objetivo já usado" : "Nenhum objetivo salvo para esta disciplina", ""));
    options.forEach(objective => selector.add(new Option(objective, objective)));
  }

  async function rememberObjective(form) {
    const objective = form.querySelector("[data-objective-field]")?.value.trim();
    if (!objective) return;
    const discipline = disciplineKey(form.querySelector("[data-discipline-field]")?.value);
    const library = await storedValue(OBJECTIVES_KEY) || {};
    library[discipline] = [objective, ...(library[discipline] || []).filter(item => item !== objective)].slice(0, 20);
    await storeValue(OBJECTIVES_KEY, library);
    await storeValue(LAST_OBJECTIVE_KEY, objective);
  }

  async function workDirectory(root, date, id, originalName) {
    const works = await childDirectory(root, "trabalhos");
    const year = await childDirectory(works, date.slice(0, 4));
    return childDirectory(year, `${date}_${safeStem(originalName)}_${id.slice(0, 8)}`);
  }

  async function ensureReadme(root) {
    const text = [
      "ClassTilpass — arquivos locais do professor",
      "",
      "trabalhos/ANO/DATA_MATERIAL_IDENTIFICADOR/original: arquivo recebido",
      "trabalhos/ANO/DATA_MATERIAL_IDENTIFICADOR/adaptado: cópia adaptada",
      "trabalhos/ANO/DATA_MATERIAL_IDENTIFICADOR/relatorios: auditoria das mudanças",
      "registro.json: contexto e situação do trabalho.",
      "",
      "Não coloque nomes, diagnósticos ou dados pessoais de estudantes nesta pasta.",
    ].join("\n");
    await writeFile(root, "LEIA-ME.txt", text);
  }

  async function chooseRoot() {
    if (!("showDirectoryPicker" in window)) throw new Error("unsupported");
    const parent = await window.showDirectoryPicker({ id: "classtilpass-root", mode: "readwrite", startIn: "documents" });
    await storeValue(ROOT_KEY, parent);
    const root = await writableRoot(true);
    await ensureReadme(root);
    return root;
  }

  function updateRootStatus(ready, message) {
    document.querySelectorAll("[data-local-root-status]").forEach(element => {
      element.textContent = message;
      element.dataset.ready = ready ? "true" : "false";
    });
  }

  async function refreshRootStatus() {
    if (!("showDirectoryPicker" in window)) {
      updateRootStatus(false, "Este navegador usará downloads. Para escolher uma pasta diretamente, use Chrome ou Edge em HTTPS.");
      return;
    }
    try {
      const root = await writableRoot(false);
      updateRootStatus(Boolean(root), root ? "Pasta ClassTilpass configurada neste computador." : "Clique para autorizar novamente a pasta local.");
    } catch (_) {
      updateRootStatus(false, "Escolha onde a pasta ClassTilpass será criada.");
    }
  }

  function historyAction(label, action) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "class-button";
    button.textContent = label;
    button.addEventListener("click", action);
    return button;
  }

  async function localHistory(askPermission = false) {
    const body = document.querySelector("[data-local-history]");
    if (!body) return;
    const status = document.querySelector("[data-local-history-status]");
    const root = await writableRoot(askPermission);
    if (!root) {
      status.textContent = "Autorize novamente a pasta para carregar os trabalhos guardados neste computador.";
      return;
    }
    const existing = new Set(Array.from(body.querySelectorAll("[data-history-id]"), row => row.dataset.historyId));
    let found = existing.size;
    let works;
    try { works = await root.getDirectoryHandle("trabalhos"); }
    catch (_) { status.textContent = "A pasta local ainda não contém trabalhos guardados."; return; }
    for await (const [, year] of works.entries()) {
      if (year.kind !== "directory") continue;
      for await (const [, work] of year.entries()) {
        if (work.kind !== "directory") continue;
        let record;
        try { record = await readJsonFile(work, "registro.json"); }
        catch (_) { continue; }
        if (!record.trabalhoId || existing.has(record.trabalhoId)) continue;
        const row = document.createElement("tr");
        row.dataset.historyId = record.trabalhoId;
        const extension = (record.arquivoAdaptado || record.arquivoOriginal || "").split(".").pop().toUpperCase();
        [record.criadoEm || "—", record.arquivoOriginal || "Material", extension || "—", record.status === "guardado_localmente" ? "Guardado localmente" : "Em processamento"]
          .forEach(value => { const cell = document.createElement("td"); cell.textContent = value; row.appendChild(cell); });
        const actions = document.createElement("td");
        if (record.arquivoAdaptado) {
          actions.appendChild(historyAction("Baixar adaptado", async () => {
            try { await downloadLocalFile(await work.getDirectoryHandle("adaptado"), record.arquivoAdaptado); }
            catch (_) { status.textContent = "O arquivo adaptado não foi encontrado na pasta local."; }
          }));
          actions.append(" ");
          actions.appendChild(historyAction("Baixar relatório", async () => {
            try { await downloadLocalFile(await work.getDirectoryHandle("relatorios"), "relatorio-classtilpass.json"); }
            catch (_) { status.textContent = "O relatório não foi encontrado na pasta local."; }
          }));
        }
        row.appendChild(actions);
        body.appendChild(row);
        existing.add(record.trabalhoId);
        found += 1;
      }
    }
    body.querySelector("[data-history-empty]")?.remove();
    status.textContent = found ? `${found} trabalho(s) encontrado(s) neste computador.` : "Nenhum trabalho foi encontrado na pasta local.";
  }

  document.querySelectorAll("[data-choose-local-root]").forEach(button => button.addEventListener("click", async () => {
    try {
      await chooseRoot();
      updateRootStatus(true, "Pasta ClassTilpass criada e autorizada.");
    } catch (error) {
      if (error.name !== "AbortError") updateRootStatus(false, "Não foi possível usar a pasta. Os downloads continuam disponíveis.");
    }
  }));

  document.querySelectorAll("[data-refresh-local-history]").forEach(button => button.addEventListener("click", async () => {
    button.disabled = true;
    try { await localHistory(true); }
    catch (_) { document.querySelector("[data-local-history-status]").textContent = "Não foi possível ler a pasta local."; }
    finally { button.disabled = false; }
  }));

  document.querySelectorAll("[data-local-work-form]").forEach(form => {
    const idField = form.querySelector("[data-local-work-id]");
    idField.value = newWorkId();
    const discipline = form.querySelector("[data-discipline-field]");
    const objective = form.querySelector("[data-objective-field]");
    const selector = form.querySelector("[data-objective-library]");
    const lastButton = form.querySelector("[data-use-last-objective]");
    refreshObjectiveLibrary(form).catch(() => {});
    discipline?.addEventListener("change", () => refreshObjectiveLibrary(form).catch(() => {}));
    selector?.addEventListener("change", () => { if (selector.value) objective.value = selector.value; });
    lastButton?.addEventListener("click", async () => {
      const last = await storedValue(LAST_OBJECTIVE_KEY);
      if (last) objective.value = last;
      else lastButton.textContent = "Nenhum objetivo anterior neste navegador";
    });
    form.addEventListener("submit", async event => {
      if (form.dataset.localPrepared === "true") return;
      const file = form.querySelector('input[type="file"]')?.files?.[0];
      if (!file) return;
      event.preventDefault();
      try {
        await rememberObjective(form);
        const root = await writableRoot(true);
        if (root) {
          const date = new Date().toISOString().slice(0, 10);
          const work = await workDirectory(root, date, idField.value, file.name);
          const originals = await childDirectory(work, "original");
          await childDirectory(work, "adaptado");
          await childDirectory(work, "relatorios");
          await writeFile(originals, file.name, file);
          await writeFile(work, "registro.json", JSON.stringify({
            trabalhoId: idField.value, criadoEm: date, arquivoOriginal: file.name, status: "enviado_para_processamento"
          }, null, 2));
        }
      } catch (_) {
        updateRootStatus(false, "O original não pôde ser copiado para a pasta local. O processamento continuará e permitirá downloads.");
      }
      form.dataset.localPrepared = "true";
      form.submit();
    });
  });

  document.querySelectorAll("[data-save-local-package]").forEach(button => button.addEventListener("click", async () => {
    const status = document.querySelector("[data-local-save-status]");
    button.disabled = true;
    try {
      const root = await writableRoot(true);
      if (!root) throw new Error("directory_not_authorized");
      const work = await workDirectory(root, button.dataset.createdAt, button.dataset.workId, button.dataset.originalName);
      const adapted = await childDirectory(work, "adaptado");
      const reports = await childDirectory(work, "relatorios");
      const [adaptedResponse, reportResponse] = await Promise.all([fetch(button.dataset.adaptedUrl), fetch(button.dataset.reportUrl)]);
      if (!adaptedResponse.ok || !reportResponse.ok) throw new Error("download_failed");
      await writeFile(adapted, button.dataset.adaptedName, await adaptedResponse.blob());
      await writeFile(reports, "relatorio-classtilpass.json", await reportResponse.blob());
      await writeFile(work, "registro.json", JSON.stringify({
        trabalhoId: button.dataset.workId, criadoEm: button.dataset.createdAt,
        arquivoOriginal: button.dataset.originalName, arquivoAdaptado: button.dataset.adaptedName,
        formato: button.dataset.adaptedName.split(".").pop().toLowerCase(), status: "guardado_localmente"
      }, null, 2));
      status.textContent = "Pacote guardado no computador. Os downloads continuam disponíveis; remova a cópia temporária somente quando não precisar mais deles.";
      button.textContent = "Pacote guardado";
      document.querySelector("[data-remove-server-copy]")?.removeAttribute("hidden");
    } catch (_) {
      status.textContent = "Não foi possível gravar diretamente na pasta. Use os dois botões de download abaixo.";
      button.disabled = false;
    }
  }));

  document.querySelectorAll("[data-remove-server-copy]").forEach(button => button.addEventListener("click", async () => {
    const status = document.querySelector("[data-local-save-status]");
    button.disabled = true;
    try {
      const finish = await fetch(button.dataset.finishUrl, { method: "POST" });
      if (!finish.ok) throw new Error("cleanup_failed");
      document.querySelectorAll("[data-server-download]").forEach(link => link.remove());
      document.querySelector("[data-save-local-package]")?.setAttribute("hidden", "");
      status.textContent = "Cópia temporária removida do servidor. O pacote permanece na pasta local escolhida.";
      button.remove();
    } catch (_) {
      status.textContent = "Não foi possível remover a cópia temporária agora. Os downloads continuam disponíveis.";
      button.disabled = false;
    }
  }));

  refreshRootStatus();
  localHistory(false).catch(() => {});
})();

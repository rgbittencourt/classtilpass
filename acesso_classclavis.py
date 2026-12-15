"""Troca e revalidação server-side das sessões próprias do ClassTilpass."""
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

APP = "classtilpass"
CAPABILITY = "app.launch"
OFFICIAL_HOST = "classclavis-homologacao.rogerio-bittencourt-1a9.workers.dev"
DEFAULT_API = f"https://{OFFICIAL_HOST}/api/v1"
VERSION = (Path(__file__).resolve().parent / "VERSION").read_text(encoding="utf-8").strip()


class AcessoNegado(RuntimeError):
    pass


def normalizar_api(valor):
    api = str(valor or DEFAULT_API).rstrip("/")
    parsed = urlparse(api)
    local = parsed.scheme == "http" and parsed.hostname in {"127.0.0.1", "localhost"}
    official = parsed.scheme == "https" and parsed.hostname == OFFICIAL_HOST and parsed.path == "/api/v1"
    if not (local or official):
        raise AcessoNegado("invalid_classclavis_url")
    return api


def _post(api, caminho, token, opener=urlopen):
    request = Request(f"{normalizar_api(api)}{caminho}", data=b"{}", method="POST",
                      headers={
                          "Authorization": f"Bearer {token}",
                          "Content-Type": "application/json",
                          "Accept": "application/json",
                          "User-Agent": f"ClassTilpass/{VERSION} (+https://github.com/rgbittencourt/classtilpass)",
                      })
    try:
        with opener(request, timeout=10) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        try:
            body = json.loads(error.read().decode("utf-8"))
        except Exception:
            body = {}
        return error.code, body
    except (URLError, TimeoutError) as error:
        raise AcessoNegado("classclavis_unavailable") from error


def trocar_concessao(api, concessao, opener=urlopen):
    if not concessao:
        raise AcessoNegado("classclavis_grant_missing")
    status, result = _post(api, "/application-sessions", concessao, opener)
    if status not in (200, 201) or result.get("app") != APP or CAPABILITY not in result.get("capabilities", []) or not result.get("sessionToken"):
        reason = result.get("error")
        if not reason:
            safe_shape = {
                "status": status,
                "app": result.get("app"),
                "capabilities": result.get("capabilities", []),
                "sessionToken": bool(result.get("sessionToken")),
                "keys": sorted(result.keys()),
            }
            reason = f"classtilpass_authorization_denied:{json.dumps(safe_shape, separators=(',', ':'))}"
        raise AcessoNegado(reason)
    return result


def verificar_sessao(api, token, opener=urlopen):
    if not token:
        raise AcessoNegado("classclavis_session_missing")
    status, result = _post(api, "/application-sessions/verify", token, opener)
    if status != 200 or not result.get("valid") or result.get("app") != APP or CAPABILITY not in result.get("capabilities", []):
        raise AcessoNegado(result.get("error", "classtilpass_session_denied"))
    return result

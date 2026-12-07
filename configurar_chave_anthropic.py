"""Grava ANTHROPIC_API_KEY em .env.local sem exibir a chave."""
import getpass
import os
from pathlib import Path


DESTINO = Path(__file__).resolve().parent / ".env.local"


def main():
    chave = getpass.getpass("Cole a chave da Anthropic (ela não será exibida): ").strip()
    if len(chave) < 20:
        print("Chave recusada: valor muito curto.")
        return 1
    linhas = DESTINO.read_text(encoding="utf-8").splitlines() if DESTINO.exists() else []
    novas, atualizada = [], False
    for linha in linhas:
        if linha.startswith("ANTHROPIC_API_KEY="):
            novas.append("ANTHROPIC_API_KEY=" + chave)
            atualizada = True
        else:
            novas.append(linha)
    if not atualizada:
        novas.append("ANTHROPIC_API_KEY=" + chave)
    DESTINO.write_text("\n".join(novas) + "\n", encoding="utf-8")
    os.chmod(DESTINO, 0o600)
    print("Chave da Anthropic gravada com segurança em .env.local.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

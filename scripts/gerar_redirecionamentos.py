"""Gera go/<nome>/index.html para os endereços /go/<nome>/ da landing antiga (Django).

Quem já compartilhou um link antigo (ex.: vinicody.com.br/go/pedis/) continua caindo no lugar certo.
Só os nomes desta lista existem: não há redirecionamento aberto.

Uso (na raiz do site):  python scripts/gerar_redirecionamentos.py
"""

from __future__ import annotations

import html
import shutil
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
UTM = "utm_source=vinicody&utm_medium=links&utm_campaign=bio"
WHATSAPP = "https://wa.me/5551982829010?text=" + quote("Olá, Vinicius! Vi seus links e quero conversar.")

DESTINOS: dict[str, str] = {
    "pedis": f"https://pedis.com.br/?{UTM}",
    "arca": f"https://arcaacademy.com.br/?{UTM}",
    "engenhocas": "https://www.youtube.com/@engenhocas.oficial",
    "youtube": "https://www.youtube.com/@engenhocas.oficial",
    "linkedin": f"https://www.linkedin.com/in/vinicody?{UTM}",
    "linkedin-jornada": f"https://www.linkedin.com/in/vinicody?{UTM}",
    "github": "https://github.com/vinicody",
    "instagram": "https://www.instagram.com/vinicody/",
    "whatsapp": WHATSAPP,
    "email": "mailto:vinicodybr@gmail.com",
    "portfolio": "/",
    # O Festis foi descontinuado: quem tinha o link antigo vai para a página de links.
    "festis": "/links/",
}

MODELO = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex">
<title>Vinicody · Redirecionando</title>
<meta http-equiv="refresh" content="0; url={url}">
<link rel="canonical" href="{url}">
<script>location.replace({url_js});</script>
</head>
<body style="font-family:system-ui,sans-serif;background:#080c14;color:#e2e8f0;padding:2rem">
<p>Redirecionando… Se não abrir sozinho, <a href="{url}" style="color:#a5b4fc">toque aqui</a>.</p>
</body>
</html>
"""


def main() -> None:
    pasta = RAIZ / "go"
    if pasta.exists():
        shutil.rmtree(pasta)
    for nome, url in DESTINOS.items():
        destino = pasta / nome / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        url_js = '"' + url.replace("\\", "\\\\").replace('"', '\\"') + '"'
        destino.write_text(
            MODELO.format(url=html.escape(url, quote=True), url_js=url_js),
            encoding="utf-8",
            newline="\n",
        )
    print(f"{len(DESTINOS)} redirecionamentos em {pasta}")


if __name__ == "__main__":
    main()

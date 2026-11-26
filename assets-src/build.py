"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://giflores.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Selo da Gi Flores redesenhado em vetor a partir do logo do Instagram (docs/ig/logo.jpg).
VINHO, BRONZE = "#5E0410", "#8F7A66"
FONTE = "'Roboto Condensed','Arial Narrow',sans-serif"


def flor(cx, cy, r, n, cor, miolo, pr=0.42, ry=0.26):
    """Flor simples de n pétalas (as florzinhas desenhadas do selo)."""
    import math
    s = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = cx + math.cos(a) * r * .55, cy + math.sin(a) * r * .55
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*pr:.1f}" ry="{r*ry:.1f}" transform="rotate({math.degrees(a):.0f} {x:.1f} {y:.1f})" fill="{cor}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r*.24:.1f}" fill="{miolo}"/>')
    return "".join(s)


def selo(texto=True):
    f = []
    f.append('<circle cx="100" cy="100" r="97" fill="#fff"/>')
    f.append('<circle cx="100" cy="100" r="95" fill="none" stroke="#E9D3CF" stroke-width="1.2"/>')
    f.append('<circle cx="100" cy="100" r="90" fill="#FBF1EE"/>')
    f.append(f'<circle cx="100" cy="100" r="87.5" fill="none" stroke="{VINHO}" stroke-width="2.4" stroke-dasharray="6.5 4.2"/>')
    # florzinhas: grupinho rosa/azul/amarelo à esquerda, gérbera laranja à direita, buquezinho no alto
    f.append(flor(25, 106, 12, 6, "#E2559A", "#F6C445"))
    f.append(flor(15, 122, 9, 8, "#F4C21B", "#C9731B", .36))
    f.append(flor(29, 123, 7, 5, "#3C7DD9", "#fff"))
    f.append(flor(171, 120, 17, 18, "#F06A21", "#B73A12", .34, .09))
    f.append(flor(171, 120, 10, 12, "#F58A3A", "#B73A12", .3, .1))
    f.append('<path d="M149 46l4 11 4-11" fill="#5E9C4B"/>')
    f.append(flor(149, 39, 7, 5, "#E2559A", "#fff"))
    f.append(flor(158, 37, 6, 5, "#F4C21B", "#C9731B"))
    f.append(flor(154, 45, 5, 5, "#F06A21", "#fff"))
    if texto:
        f.append(f'<text x="96" y="38" text-anchor="middle" font-family="{FONTE}" font-weight="400" font-size="19" letter-spacing=".5" fill="{BRONZE}">4232-2778</text>')
        f.append(f'<text x="92" y="90" text-anchor="middle" font-family="{FONTE}" font-weight="700" font-style="italic" font-size="34" textLength="146" lengthAdjust="spacingAndGlyphs" fill="{VINHO}">GI FLORES</text>')
        f.append(f'<rect x="40" y="99" width="114" height="32" rx="5" fill="{VINHO}"/>')
        f.append(f'<text x="97" y="122.5" text-anchor="middle" font-family="{FONTE}" font-weight="700" font-size="22" fill="#fff">(Rômulo)</text>')
        f.append(f'<text x="100" y="168" text-anchor="middle" font-family="{FONTE}" font-weight="400" font-size="21" letter-spacing=".5" fill="{BRONZE}">S.C.S - SP</text>')
    return '<svg viewBox="0 0 200 200" aria-hidden="true">' + "".join(f) + "</svg>"


MARCA = selo()


# Vitrine e opções de estilo do pedido: fotos e legendas tiradas dos posts do Instagram da loja.
# (id, foto, largura, altura, nome, trecho da legenda do post, mês do post, selo)
ESTILOS = [
 ("lirios", "lirios-rosa.jpg", 720, 960, "Buquê de lírios rosa", "Um clássico que nunca perde o trono: nosso buquê de lírios rosa!", "jul. 2026", "Campeão de vendas"),
 ("tropical", "tropical.jpg", 720, 960, "Orquídeas com flores tropicais", "Misturar orquídeas com flores tropicais sempre dá um resultado surpreendente.", "jul. 2026", ""),
 ("tonsrosa", "tons-rosa.jpg", 720, 799, "Buquê em tons rosa", "", "set. 2026", ""),
 ("copo", "copo-de-leite.jpg", 720, 960, "Copos-de-leite e lírios", "Arranjo sofisticado com copos-de-leite e lírios.", "ago. 2026", ""),
 ("ursinho", "ursinho.jpg", 720, 960, "Flores com ursinho", "Não precisa de data especial para arrancar um sorriso de quem a gente ama.", "jun. 2026", ""),
 ("festival", "festival.jpg", 720, 960, "Buquê colorido", "Festival de buquês! Já escolheu o seu preferido?", "fev. 2026", ""),
 ("liriosbq", "lirios-buque.jpg", 720, 960, "Buquê de lírios", "Nossos buquês de lírio! Feito sob encomenda.", "mar. 2026", ""),
 ("lilas", "rosas-lilas.jpg", 720, 960, "Rosas lilás na caixa", "", "fev. 2026", ""),

 ("cha", "cha-de-bebe.jpg", 720, 960, "Chá de bebê", "Nossos arranjos foram feitos com muito carinho para dar as boas-vindas ao maior amor do mundo.", "out. 2026", ""),
]
VITRINE, OPCOES = [], []
for i, (k, img, w, h, nome, frase, mes, selo_txt) in enumerate(ESTILOS):
    lazy = ''
    VITRINE.append(
        f'<figure class="pc{" pc-big" if i == 0 else ""}"><div class="ph"><img src="img/{img}" alt="{nome}, feito pela Gi Flores" width="{w}" height="{h}"{lazy}>'
        + (f'<span class="fita">{selo_txt}</span>' if selo_txt else '') + '</div>'
        f'<figcaption><h3>{nome}</h3>' + (f'<q>{frase}</q>' if frase else '') +
        f'<small>Instagram · {mes}</small><button type="button" class="quero" data-estilo="{k}">Quero um assim</button></figcaption></figure>')
    OPCOES.append(f'<label class="op"><input type="radio" name="estilo" value="{k}" data-nome="{nome}"><img src="img/{img}" alt="" width="{w}" height="{h}"><span>{nome}</span></label>')
OPCOES.append('<label class="op op-outro"><input type="radio" name="estilo" value="outro" data-nome="Outro estilo (vou explicar)"><span class="op-ic" aria-hidden="true">?</span><span>Outro, vou explicar</span></label>')

I = {
 "MARCA": MARCA,
 "VITRINE": "\n".join(VITRINE),
 "OPCOES": "\n".join(OPCOES),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")

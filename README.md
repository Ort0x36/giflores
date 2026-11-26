# Floricultura Gi Flores · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - O selo da loja é redesenhado em vetor na função `selo()` (comparação com o original em `../docs/logo-comparacao.png`).
  - A vitrine e as opções de estilo do pedido saem da lista `ESTILOS` (foto, nome, trecho da legenda do post, mês).
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW`.
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (usa o mesmo selo do `build.py`).
- `WHATSAPP_NUMBER` fica no fim de `assets-src/index.src.html`. Vazio na prévia. A bio do Instagram aponta para wa.me/5511983530765; confirmar com a loja antes de ligar.
- Fotos em `img/`: posts do Instagram @floriculturagiflores (fev. a out. 2026), usadas só na prévia. `tons-rosa.jpg` foi recortada para tirar o texto do post. Nenhuma foto com criança.
- Fontes: Roboto Condensed (títulos, igual ao logo), Lora (cartão e legendas) e Source Sans 3 (texto), pelo Google Fonts.

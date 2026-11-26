"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
import importlib.util, sys
_src = (HERE / "build.py").read_text(encoding="utf-8").split("\nI = {")[0]
_ns = {"__file__": str(HERE / "build.py")}; exec(_src, _ns)
MARCA = _ns["MARCA"]
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@1,400&family=Roboto+Condensed:ital,wght@0,400;0,700;1,800&family=Source+Sans+3:wght@600;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#FBF3F0;font-family:"Source Sans 3";position:relative}}
.ft{{position:absolute;right:0;top:0;width:470px;height:630px;overflow:hidden}}
.ft img{{width:100%;height:100%;object-fit:cover;object-position:50% 40%}}
.ft::before{{content:"";position:absolute;inset:0;box-shadow:inset 26px 0 0 #5E0410}}
.tx{{position:absolute;left:64px;top:56px;width:640px}}
.top{{display:flex;align-items:center;gap:28px}}
.top svg{{width:220px;height:220px;flex:none;filter:drop-shadow(0 10px 20px rgba(63,3,11,.25))}}
.k{{font:400 22px "Roboto Condensed";letter-spacing:.16em;text-transform:uppercase;color:#6B5645}}
h1{{font:italic 800 86px/0.95 "Roboto Condensed";color:#5E0410;margin-top:8px}}
p{{font:italic 400 33px/1.3 Lora;color:#2B1115;margin:34px 0 30px;max-width:610px}}
.b{{display:flex;gap:14px}}
.b span{{display:inline-flex;align-items:center;gap:10px;padding:12px 22px;border-radius:999px;background:#fff;border:2px solid #E8D3CE;font:700 24px "Source Sans 3";color:#2B1115}}
.b .st{{color:#C98A00;letter-spacing:2px}}
.b .v{{background:#5E0410;border-color:#5E0410;color:#fff}}
</style></head><body>
<div class="ft"><img src="{IMG}/lirios-rosa.jpg"></div>
<div class="tx">
 <div class="top">{MARCA}<div><div class="k">Floricultura</div><h1>Gi Flores</h1><div class="k" style="margin-top:14px">São Caetano do Sul</div></div></div>
 <p>Buquês e arranjos sob encomenda. Escolha o estilo, escreva o cartão e peça pelo WhatsApp.</p>
 <div class="b"><span><b class="st">★★★★★</b> 4,7 no Google</span><span class="v">Box 05 · São José</span></div>
</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")

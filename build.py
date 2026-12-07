#!/usr/bin/env python3
# Gera web/app.js (a tela) a partir de web/cartao.html. O cartão do chat só carrega este arquivo.
import json, os, re
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web')
s = open(os.path.join(d, 'cartao.html')).read()
css = re.search(r'<style>(.*?)</style>', s, re.S).group(1)
body = re.search(r'<body>(.*?)<script>', s, re.S).group(1)
js = re.search(r'<script>(.*?)</script>\s*</body>', s, re.S).group(1)
out = (f"(() => {{ const st = document.createElement('style'); st.textContent = {json.dumps(css)}; document.head.appendChild(st);\n"
       f"document.body.innerHTML = {json.dumps(body)}; }})();\n{js}")
open(os.path.join(d, 'app.js'), 'w').write(out)
os.chmod(os.path.join(d, 'app.js'), 0o644)

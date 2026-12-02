"""Genera index.html (versión Vercel + Supabase) a partir de src/app.html (versión artefacto de Claude).
Uso: python3 build.py
"""
import sys
src = open('src/app.html', encoding='utf-8').read()
shim = open('src/supabase-shim.html', encoding='utf-8').read()
marker = '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>\n<script>'
if src.count(marker) != 1: sys.exit('No encuentro el punto de inserción del cliente de Supabase')
s = src.replace(marker, shim + '\n' + marker)
# textos que solo cambian en la versión web
for a, b in [('Se guarda solo en este navegador hasta conectar Supabase', 'Guardado en tu base de datos (Supabase)'),
             ('Prototipo v0.1 · datos del documento de readaptación', 'v1.0')]:
    if s.count(a) == 1: s = s.replace(a, b)
s = s.replace('Guardado en la base de datos de la app', 'Guardado en Supabase').replace('Guardado solo en este navegador', 'Sin conexión: guardado en este navegador')
s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
s = s.replace('<title>READAPT.APP</title>', '<title>READAPT.APP</title>\n<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">\n<link rel="manifest" href="/manifest.webmanifest">\n<meta name="theme-color" content="#15211b">\n<meta name="apple-mobile-web-app-title" content="READAPT">', 1)
open('index.html', 'w', encoding='utf-8').write(s)
print('index.html generado:', len(s), 'caracteres')

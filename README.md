# READAPT.APP

App privada de readaptación.

## Cómo se trabaja
1. Los cambios se hacen en `src/app.html` y se prueban primero en el artefacto de Claude (READAPT.APP).
2. Cuando se aprueban, `python3 build.py` genera `index.html` con el acceso y la base de datos de Supabase.
3. Al subir a `main`, Vercel publica la app.

## Archivos
- `src/app.html`: la app (versión artefacto de Claude).
- `src/supabase-shim.html`: acceso con enlace al correo, base de datos (tabla `docs`) y descargas.
- `build.py`: une los dos y genera `index.html`.
- `index.html` + `vercel.json`: lo que publica Vercel. `src/` y `build.py` no se publican (`.vercelignore`).

Base de datos: Supabase, proyecto `readapt` (Fráncfort). Cada usuario solo ve sus datos.

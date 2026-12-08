# Piracy Sentinel · Centinela de Piratería

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/BENDER35/piracy-sentinel/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)

Herramienta **defensiva** de auditoría y cumplimiento que detecta **indicios** de
piratería de software y de descarga de material protegido por derechos de autor.
No descarga, no distribuye y no elude protecciones.

> **Aviso legal y ético.** Este proyecto está pensado para que organizaciones,
> centros educativos y familias auditen sus propios equipos y redes. No es una
> herramienta para localizar, descargar ni compartir contenido no autorizado.
> Respete la privacidad y la legislación aplicable.

## Documentación / Documentation

| Idioma | README | Guía didáctica |
|---|---|---|
| Español | [README.es.md](README.es.md) | [GUIA_DIDACTICA.es.md](GUIA_DIDACTICA.es.md) |
| English | [README.en.md](README.en.md) | [GUIA_DIDACTICA.en.md](GUIA_DIDACTICA.en.md) |
| Bable / Asturianu | [README.ast.md](README.ast.md) | [GUIA_DIDACTICA.ast.md](GUIA_DIDACTICA.ast.md) |
| Català | [README.ca.md](README.ca.md) | [GUIA_DIDACTICA.ca.md](GUIA_DIDACTICA.ca.md) |
| Andaluz | [README.an.md](README.an.md) | [GUIA_DIDACTICA.an.md](GUIA_DIDACTICA.an.md) |

## Inicio rápido

```bash
python3 piracy_sentinel.py self-test
python3 piracy_sentinel.py scan ~/Descargas
python3 piracy_sentinel.py url https://ejemplo.com/juego.torrent
python3 piracy_sentinel.py --format json --output informe.json scan .
```

## Repositorios espejo

- GitHub: <https://github.com/BENDER35/piracy-sentinel>
- GitLab: <https://gitlab.com/BENDER_5000/piracy-sentinel>

La sincronización bidireccional se realiza con `scripts/mirror-sync.sh` y la
automatización local programada. Consulte `README.es.md#mirror`.

## Licencia

MIT © 2026 BENDER35. Véase [LICENSE](LICENSE).

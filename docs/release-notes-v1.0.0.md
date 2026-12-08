# Piracy Sentinel 1.0.0

Detector **defensivo** de indicios de piratería de software y de descarga de
material protegido por derechos de autor. No descarga, no distribuye y no elude
protecciones.

## Contenido de la release

| Artefacto | Plataforma |
|---|---|
| `piracy-sentinel-1.0.0-linux-x86_64` | Linux x86_64 (x86-64 base, glibc 2.14+) |
| `piracy-sentinel-1.0.0-windows-x86_64.exe` | Windows x86_64 |
| `piracy-sentinel-1.0.0-macos-arm64` | macOS Apple Silicon |
| `piracy_sentinel-1.0.0.pyz` | Cualquier SO con Python 3.8+ |
| `piracy-sentinel-1.0.0-release.zip` | Todo lo anterior + código y documentación |
| `SHA256SUMS` | Comprobación de integridad |

## Documentación

- [README en español](https://github.com/BENDER35/piracy-sentinel/blob/main/README.es.md)
- [Didactic guide in English](https://github.com/BENDER35/piracy-sentinel/blob/main/GUIA_DIDACTICA.en.md)
- [Guía didáutica n'asturianu](https://github.com/BENDER35/piracy-sentinel/blob/main/GUIA_DIDACTICA.ast.md)
- [Guia didàctica en català](https://github.com/BENDER35/piracy-sentinel/blob/main/GUIA_DIDACTICA.ca.md)
- [Guía didáutica en andaluh](https://github.com/BENDER35/piracy-sentinel/blob/main/GUIA_DIDACTICA.an.md)

## Verificación

```bash
sha256sum -c SHA256SUMS
./piracy-sentinel-1.0.0-linux-x86_64 self-test
```

Repositorio espejo: <https://github.com/BENDER35/piracy-sentinel>

Licencia MIT © 2026 BENDER35.

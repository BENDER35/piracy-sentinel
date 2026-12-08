# Verificación de la release 1.0.0

Fecha: 2026-12-08.

## 1. Calidad del código

```text
python3 -m unittest discover -s tests -v   ->  14 tests OK
python3 piracy_sentinel.py self-test        ->  TODO CORRECTO
```

## 2. Ejecutables

| Plataforma | Compilado en | Verificación |
|---|---|---|
| Linux x86_64 | Contenedor `ubuntu:22.04` (PyInstaller 6.11) | `self-test` OK; x86-64 base, sin AVX2; glibc 2.14+ |
| Windows x86_64 | Docker + Wine (PyInstaller 5.13) | `self-test` OK bajo Wine y en GitHub Actions `windows-latest` |
| macOS arm64 | GitHub Actions `macos-latest` | `self-test` OK en macOS real |
| Python `.pyz` | Linux local | `self-test` OK |

El workflow `.github/workflows/release.yml` compiló y probó los tres sistemas y
publicó los artefactos en:

- GitHub: <https://github.com/BENDER35/piracy-sentinel/releases/tag/v1.0.0>
- GitLab: <https://gitlab.com/BENDER_5000/piracy-sentinel/-/releases/v1.0.0>

## 3. Integridad

`SHA256SUMS` publicado junto a los binarios:

```text
bee4a2c7c6ded4d273d3a71d59efdc8ecb72cacd052fef90aae7edb1665ac5a0  piracy-sentinel-1.0.0-linux-x86_64
8e80f3c2b9d22571e9398e73298d29f5280609dc5dae16c05cd69d09ca339e61  piracy-sentinel-1.0.0-macos-arm64
8c2d513d4b7d7354797898c640c5e30d9710f09b82e3260c4704153528a116c5  piracy-sentinel-1.0.0-windows-x86_64.exe
6dac59fc049c80b66d382db795783552d5659ca520db14e7e182ce83c12de8fe  piracy_sentinel-1.0.0.pyz
```

`sha256sum -c SHA256SUMS` devolvió `OK` para los cuatro artefactos.

## 4. Espejo bidireccional

| Dirección | Prueba | Resultado |
|---|---|---|
| GitHub → GitLab | Commit `73af806` creado sólo en GitHub; automatización programada a las 13:57:51 | GitLab actualizado a `73af806` |
| GitLab → GitHub | Commit `5c7d671` creado sólo en GitLab; ejecución manual de `scripts/mirror-sync.sh` | GitHub actualizado a `5c7d671` |

Ambos remotos terminaron en el mismo commit:

```text
github  7bf905c2947a9bc673de31f0f0b05a379a712e86
gitlab  7bf905c2947a9bc673de31f0f0b05a379a712e86
```

La automatización activa se ejecuta cada 10 minutos:

```text
cd /home/bender/Descargas/adapta_inf_leg_5000 && ./scripts/mirror-sync.sh
```

El script es idempotente y no toca el repositorio si hay cambios sin confirmar.

## 5. Limitaciones conocidas

- No se publica binario macOS Intel; los equipos Intel pueden usar el `.pyz`
  (Python 3.8+) o compilar con `build/build_macos.sh` en su propio Mac.
- La detección es heurística: un hallazgo es un indicio, no una prueba.
- La lista de dominios es una muestra editable, no exhaustiva.

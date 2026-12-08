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
98ca6d2cbb42a3079e6a190f84f4149f38672415488a1d62832a55af35007ce9  piracy-sentinel-1.0.0-macos-arm64
705b7bf546687068c6da5083f1564fcaaa67e19d1ecfae1364c92b51ec3c3852  piracy-sentinel-1.0.0-windows-x86_64.exe
ed8def083bdcce3358a420606ad895eb7f2bb87edfdd760eedff2ccc3874a25e  piracy_sentinel-1.0.0.pyz
```

`sha256sum -c SHA256SUMS` devolvió `OK` para los cuatro artefactos.

## 4. Espejo bidireccional

| Dirección | Prueba | Resultado |
|---|---|---|
| GitHub → GitLab | Commit `73af806` creado sólo en GitHub; automatización programada a las 13:57:51 | GitLab actualizado a `73af806` |
| GitLab → GitHub | Commit `5c7d671` creado sólo en GitLab; ejecución manual de `scripts/mirror-sync.sh` | GitHub actualizado a `5c7d671` |

Ambos remotos terminaron en el mismo commit:

```text
github  73af80674a5a0e23c69751f3648d2adbbf2ece36
gitlab  73af80674a5a0e23c69751f3648d2adbbf2ece36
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

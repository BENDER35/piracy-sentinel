# Piracy Sentinel · Centinela de Piratería (andaluh)

Herramienta **defensiva** d'auditoría y cumplimiento que detecta **índisio** de
piratería de software y de descarga de material protejío por loh derecho de
autor en equipo y rede locale.

- Versión: **1.0.0**
- Licencia: **MIT**
- Requisito: **Python 3.8 o superior** (solo biblioteca ehtándar)
- Sistema: **Linux, Windows y macOS**

> **Aviso legá y étnico.** Ehta herramienta no descarga, no distribuye y no
> evita proteccione. Solo analiza nombre de fichero, texto y URL contra una base
> de indicadore configurable. Úsala namá en equipo y rede de loh que seah
> reponsable o pa loh que tengah autorización expresa. Repeta la privasidá y la
> normativa aplicable.

---

## 1. Qué detecta

| Categoría | Ejemplo | Severidá |
|---|---|---|
| `palabra_clave` | `keygen`, `crack`, `warez`, `nulled`, `activador` | arta / media / baha |
| `patron_release` | `S01E02.1080p.x265`, `BDRip`, `WEB-DL` | media |
| `grupo_escena` | `RARBG`, `YIFY`, `FitGirl`, `SKIDROW`, `ElAmigos` | arta |
| `archivo_p2p` | fichero `.torrent`, `.nzb`, `.ed2k` | media |
| `enlace_p2p` | `magnet:?xt=urn:btih:…`, `ed2k://` | arta |
| `dominio_descarga` | dominio de descarga direta/warez de la base | arta |
| `esquema_p2p` | `magnet:`, `torrent:`, `gnutella:` | arta |

La base de indicadore ehtá en [`data/indicators.json`](data/indicators.json) y se
pue editar entera. Tambié puedeh meté tu propio fichero con
`--indicators ruta.json`.

## 2. Instalación

No nesesita dependensia externa.

```bash
git clone https://github.com/BENDER35/piracy-sentinel.git
cd piracy-sentinel
python3 piracy_sentinel.py self-test
```

En Windows puedeh usá `py` en vé de `python3`.

En la página de *releases* hay ejecutable preparao:

| Sistema | Artefacto |
|---|---|
| Linux x86_64 | `piracy-sentinel-1.0.0-linux-x86_64` |
| Windows x86_64 | `piracy-sentinel-1.0.0-windows-x86_64.exe` |
| macOS Intel / Apple Silicon | `piracy-sentinel-1.0.0-macos-*` |
| Cualquié SO con Python | `piracy_sentinel-1.0.0.pyz` |

## 3. Uso

### 3.1 Analizá fichero y carpeta

```bash
python3 piracy_sentinel.py scan ~/Descarga
python3 piracy_sentinel.py scan . /media/usb --exclude node_modules
python3 piracy_sentinel.py --min-severity medium scan /srv/compartío
```

### 3.2 Analizá una URL o un dominio

```bash
python3 piracy_sentinel.py url https://ejemplo.com/juego.torrent
python3 piracy_sentinel.py url ejemplo.com otro-sitio.example
```

### 3.3 Analizá el historial del navegador (opcional)

```bash
python3 piracy_sentinel.py history --browsers chrome,firefox,edge,brave
```

Trabaja sobre una **copia temporal** de la base del historial, nunca sobre el
original. Pue contené dato personale: trátalo según tu normativa.

### 3.4 Formato de salía y código de retorno

```bash
python3 piracy_sentinel.py --format json --output informe.json scan .
python3 piracy_sentinel.py --format csv  --output informe.csv  scan .
```

| Código | Significao |
|---|---|
| `0` | Sin hallasgo (o ayuda mostraha) |
| `1` | Error de ejecucción |
| `2` | Se han encontrao índisio |

### 3.5 Opcione principale

| Opción | Descripción |
|---|---|
| `--indicators RUTA` | Base de indicadore JSON personalisá |
| `--min-severity {low,medium,high}` | Umbral mínimo de severidá |
| `--format {text,json,csv}` | Formato de salía |
| `--output, -o RUTA` | Fichero de salía |
| `--no-content` | No inspeccioná el contenio de loh fichero |
| `--max-content-bytes N` | Límite de lettura por fichero (2 MiB por defeto) |
| `--exclude NOMBRE` | Direutorio a esluí (repetible) |
| `self-test` | Autocomprobación sin tocá el sistema |

## 4. Personalisá loh indicadore

Crea un JSON partial; se fusiona con la base integrada:

```json
{
  "keywords": { "high": ["mi-software-pirata"] },
  "domains": ["descarga-ejemplo.example"],
  "scene_groups": ["MI-GRUPO"]
}
```

```bash
python3 piracy_sentinel.py --indicators mis_indicadores.json scan .
```

Pa reducí falso positivo, sube el umbral con `--min-severity medium`.

## 5. Limitacione

- Detecta **índisio**, no prueba de delito. Un nombre pue sé legítimo.
- No desifra sifrao, no analiza tráfico de rede y no borra fichero.
- No suhtituye a un antivirú, a un EDR ni al asesoramiento jurídico.
- Loh binario no se analizan por el contenio (solo por el nombre).
- La lista de dominio e una muestra; amplíala según tu contexto.

## 6. Privasidá y cumplimiento

- El análisis e **local**; no se manda na a Internet.
- El historial se lee de una **copia** y solo si el usuario lo pide.
- Loh informe puede contené ruta y URL: protégelo.
- Informa a la persona afectá y basa el tratamiento en tu normativa
  (RGPD, LPI, etc.).

## 7. Compilá ejecutable

```bash
# Linux / macOS
./build/build_linux.sh      # o ./build/build_macos.sh
# Windows (PowerShell)
.\build\build_windows.ps1
# Toh loh artefacto
./build/build_all.sh
```

Loh binario nativo pa loh tre sistema tambié se generan en GitHub Actions con
la etiqueta `v1.0.0` (vel `.github/workflows/release.yml`).

## 8. Mirror (GitHub ↔ GitLab)

- GitHub: <https://github.com/BENDER35/piracy-sentinel>
- GitLab: <https://gitlab.com/BENDER_5000/piracy-sentinel>

```bash
./scripts/mirror-sync.sh
```

El script jase `fetch` de loh do remoto, integra loh cambio, empuja `main` a
loh do y e **idempotente** (si ya ehtán iguale, no jase na). Programa una tarea
(cron, Programador de tarea o `systemd --user`) cada 10 minuto. Loh workflow de
CI (`.github/workflows/mirror.yml` y `.gitlab-ci.yml`) tambié pueden espejá en
cada push si configuras `GITLAB_TOKEN` y `GITHUB_TOKEN`.

## 9. Estructura del proyecto

```
piracy_sentinel.py        Motor y CLI
data/indicators.json      Base de indicadore editable
tests/                    Prueba unitaria
build/                    Script de compilación
scripts/mirror-sync.sh    Sincronisación GitHub ↔ GitLab
docs/                     Nota de diseño y seguridá
```

## 10. Licencia

MIT © 2026 BENDER35. Vel [LICENSE](LICENSE).

La herramienta se ofrece «tal cual», sin garantía. El uso indebío e
repponsabilidá esclusiva de quien la ejecuta.

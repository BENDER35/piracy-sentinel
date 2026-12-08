# Piracy Sentinel · Centinela de Piratería

Herramienta **defensiva** de auditoría y cumplimiento (compliance) que detecta
**indicios** de piratería de software y de descarga de material protegido por
derechos de autor en equipos y redes locales.

- Versión: **1.0.0**
- Licencia: **MIT**
- Requisitos: **Python 3.8 o superior** (sólo biblioteca estándar)
- Sistemas: **Linux, Windows y macOS**

> **Aviso legal y ético.** Esta herramienta no descarga, no distribuye y no
> elude protecciones. Sólo analiza nombres de ficheros, texto y URLs contra una
> base de indicadores configurable. Úsela únicamente sobre equipos y redes de
> los que sea responsable o para los que tenga autorización expresa. Respete la
> privacidad y la normativa de protección de datos.

---

## 1. Qué detecta

| Categoría | Ejemplos | Severidad |
|---|---|---|
| `palabra_clave` | `keygen`, `crack`, `warez`, `nulled`, `activador` | alta / media / baja |
| `patron_release` | `S01E02.1080p.x265`, `BDRip`, `WEB-DL` | media |
| `grupo_escena` | `RARBG`, `YIFY`, `FitGirl`, `SKIDROW`, `ElAmigos` | alta |
| `archivo_p2p` | ficheros `.torrent`, `.nzb`, `.ed2k` | media |
| `enlace_p2p` | `magnet:?xt=urn:btih:…`, `ed2k://` | alta |
| `dominio_descarga` | dominios de descarga directa/warez de la base | alta |
| `esquema_p2p` | `magnet:`, `torrent:`, `gnutella:` | alta |

La base de indicadores está en [`data/indicators.json`](data/indicators.json) y
es totalmente editable. También puede aportar su propio fichero con
`--indicators ruta.json`.

## 2. Instalación

No requiere dependencias externas.

```bash
git clone https://github.com/BENDER35/piracy-sentinel.git
cd piracy-sentinel
python3 piracy_sentinel.py self-test
```

En Windows puede usar `py` en lugar de `python3`.

También puede descargar un ejecutable de la página de *releases*:

| Sistema | Artefacto |
|---|---|
| Linux x86_64 | `piracy-sentinel-1.0.0-linux-x86_64` |
| Windows x86_64 | `piracy-sentinel-1.0.0-windows-x86_64.exe` |
| macOS Intel / Apple Silicon | `piracy-sentinel-1.0.0-macos-*` |
| Cualquier SO con Python | `piracy_sentinel-1.0.0.pyz` |

## 3. Uso

### 3.1 Analizar ficheros y carpetas

```bash
python3 piracy_sentinel.py scan ~/Descargas
python3 piracy_sentinel.py scan . /media/usb --exclude node_modules
python3 piracy_sentinel.py --min-severity medium scan /srv/compartido
```

### 3.2 Analizar una URL o dominio

```bash
python3 piracy_sentinel.py url https://ejemplo.com/juego.torrent
python3 piracy_sentinel.py url ejemplo.com otro-sitio.example
```

### 3.3 Analizar el historial del navegador (opcional)

```bash
python3 piracy_sentinel.py history --browsers chrome,firefox,edge,brave
```

Trabaja sobre una **copia temporal** de la base de historial, nunca sobre el
original. Puede contener datos personales: trátelo según su normativa.

### 3.4 Formatos de salida y códigos de retorno

```bash
python3 piracy_sentinel.py --format json --output informe.json scan .
python3 piracy_sentinel.py --format csv  --output informe.csv  scan .
```

| Código | Significado |
|---|---|
| `0` | Sin hallazgos (o ayuda mostrada) |
| `1` | Error de ejecución |
| `2` | Se han encontrado indicios |

### 3.5 Opciones principales

| Opción | Descripción |
|---|---|
| `--indicators RUTA` | Base de indicadores JSON personalizada |
| `--min-severity {low,medium,high}` | Umbral mínimo de severidad |
| `--format {text,json,csv}` | Formato de salida |
| `--output, -o RUTA` | Fichero de salida |
| `--no-content` | No inspeccionar el contenido de los ficheros |
| `--max-content-bytes N` | Límite de lectura por fichero (2 MiB por defecto) |
| `--exclude NOMBRE` | Directorio a excluir (repetible) |
| `self-test` | Autocomprobación sin tocar el sistema |

## 4. Personalizar los indicadores

Cree un JSON parcial; se fusionará con la base integrada:

```json
{
  "keywords": { "high": ["mi-software-pirata"] },
  "domains": ["descargas-ejemplo.example"],
  "scene_groups": ["MI-GRUPO"]
}
```

```bash
python3 piracy_sentinel.py --indicators mis_indicadores.json scan .
```

Para reducir falsos positivos, suba el umbral con `--min-severity medium`.

## 5. Limitaciones

- Detecta **indicios**, no prueba de delito. Un nombre puede ser legítimo.
- No descifra cifrado, no analiza tráfico de red y no borra ficheros.
- No sustituye a un antivirus, a un EDR ni al asesoramiento jurídico.
- Los binarios no se analizan por contenido (sólo por nombre).
- La lista de dominios es una muestra; amplíela según su contexto.

## 6. Privacidad y cumplimiento

- El análisis es **local**; no se envía nada a Internet.
- El historial se lee de una **copia** y sólo si el usuario lo pide.
- Los informes pueden contener rutas y URLs: protégalos.
- Informe a las personas afectadas y base el tratamiento en su normativa
  (RGPD/LOPDGDD, LPI, etc.).

## 7. Compilar ejecutables

```bash
# Linux / macOS
./build/build_linux.sh      # o ./build/build_macos.sh
# Windows (PowerShell)
.\build\build_windows.ps1
# Todos los artefactos
./build/build_all.sh
```

Los binarios nativos para los tres sistemas se generan también en GitHub
Actions con la etiqueta `v1.0.0` (véase `.github/workflows/release.yml`).

## 8. Mirror (GitHub ↔ GitLab)

Repositorios:

- GitHub: <https://github.com/BENDER35/piracy-sentinel>
- GitLab: <https://gitlab.com/BENDER_5000/piracy-sentinel>

### 8.1 Sincronización manual o programada

```bash
./scripts/mirror-sync.sh
```

El script:

1. Hace `fetch` de ambos remotos.
2. Integra los cambios con `merge --no-edit` (estrategia `ours` sólo si hay
   conflicto, avisando).
3. Empuja la rama `main` a ambos remotos.
4. Es **idempotente**: si ya están iguales, no hace nada.

Para automatizarlo, cree una tarea programada (cron, Programador de tareas o
`systemd --user`) que ejecute el script cada 10 minutos. El repositorio incluye
también workflows de CI (`.github/workflows/mirror.yml` y `.gitlab-ci.yml`) que
pueden espejar en cada push si configura los secretos `GITLAB_TOKEN` y
`GITHUB_TOKEN`.

## 9. Estructura del proyecto

```
piracy_sentinel.py        Motor y CLI
data/indicators.json      Base de indicadores editable
tests/                    Pruebas unitarias
build/                    Scripts de compilación
scripts/mirror-sync.sh    Sincronización GitHub ↔ GitLab
docs/                     Notas de diseño y seguridad
```

## 10. Licencia

MIT © 2026 BENDER35. Véase [LICENSE](LICENSE).

La herramienta se ofrece «tal cual», sin garantías. El uso indebido es
responsabilidad exclusiva de quien la ejecuta.

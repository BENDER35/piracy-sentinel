# Piracy Sentinel · Centinela de Piratería (asturianu / bable)

Ferramienta **defensiva** d'auditoría y cumplimientu que detecta **indicios** de
piratería de software y de descarga de material protexíu polos derechos d'autor
n'equipos y redes locales.

- Versión: **1.0.0**
- Llicencia: **MIT**
- Requisitos: **Python 3.8 o superior** (solo biblioteca estándar)
- Sistemes: **Linux, Windows y macOS**

> **Avisu llegal y éticu.** Esta ferramienta nun descarga, nun distribúi y nun
> evita proteiciones. Solo analiza nomes de ficheros, testu y URLs contra una
> base d'indicadores configurable. Úsala namás n'equipos y redes de los que
> seyas responsable o pa los que tengas autorización espresa. Respeta la
> privacidá y la normativa aplicable.

---

## 1. Qué detecta

| Categoría | Exemplos | Severidá |
|---|---|---|
| `palabra_clave` | `keygen`, `crack`, `warez`, `nulled`, `activador` | alta / media / baxa |
| `patron_release` | `S01E02.1080p.x265`, `BDRip`, `WEB-DL` | media |
| `grupo_escena` | `RARBG`, `YIFY`, `FitGirl`, `SKIDROW`, `ElAmigos` | alta |
| `archivo_p2p` | ficheros `.torrent`, `.nzb`, `.ed2k` | media |
| `enlace_p2p` | `magnet:?xt=urn:btih:…`, `ed2k://` | alta |
| `dominio_descarga` | dominios de descarga direuta/warez de la base | alta |
| `esquema_p2p` | `magnet:`, `torrent:`, `gnutella:` | alta |

La base d'indicadores ta en [`data/indicators.json`](data/indicators.json) y
puede editase dafechu. Tamién pues apurrir el to propiu ficheru con
`--indicators ruta.json`.

## 2. Instalación

Nun fai falta nenguna dependencia esterna.

```bash
git clone https://github.com/BENDER35/piracy-sentinel.git
cd piracy-sentinel
python3 piracy_sentinel.py self-test
```

En Windows puedes usar `py` en cuenta de `python3`.

Na páxina de *releases* hai executables preparaos:

| Sistema | Artefactu |
|---|---|
| Linux x86_64 | `piracy-sentinel-1.0.0-linux-x86_64` |
| Windows x86_64 | `piracy-sentinel-1.0.0-windows-x86_64.exe` |
| macOS Intel / Apple Silicon | `piracy-sentinel-1.0.0-macos-*` |
| Cualquier SO con Python | `piracy_sentinel-1.0.0.pyz` |

## 3. Usu

### 3.1 Analizar ficheros y carpetes

```bash
python3 piracy_sentinel.py scan ~/Descargas
python3 piracy_sentinel.py scan . /media/usb --exclude node_modules
python3 piracy_sentinel.py --min-severity medium scan /srv/compartíu
```

### 3.2 Analizar una URL o un dominiu

```bash
python3 piracy_sentinel.py url https://exemplo.com/xuegu.torrent
python3 piracy_sentinel.py url exemplo.com otru-sitiu.example
```

### 3.3 Analizar l'historial del navegador (opcional)

```bash
python3 piracy_sentinel.py history --browsers chrome,firefox,edge,brave
```

Trabaya sobre una **copia temporal** de la base del historial, nunca sobre
l'orixinal. Pue contener datos personales: trátalos según la to normativa.

### 3.4 Formatos de salida y códigos de retornu

```bash
python3 piracy_sentinel.py --format json --output informe.json scan .
python3 piracy_sentinel.py --format csv  --output informe.csv  scan .
```

| Códigu | Significáu |
|---|---|
| `0` | Ensin hallazgos (o ayuda amosada) |
| `1` | Error d'execución |
| `2` | Atopáronse indicios |

### 3.5 Opciones principales

| Opción | Descripción |
|---|---|
| `--indicators RUTA` | Base d'indicadores JSON personalizada |
| `--min-severity {low,medium,high}` | Umbral mínimu de severidá |
| `--format {text,json,csv}` | Formatu de salida |
| `--output, -o RUTA` | Ficheru de salida |
| `--no-content` | Nun inspeicionar el conteníu de los ficheros |
| `--max-content-bytes N` | Llende de llectura por ficheru (2 MiB por defeutu) |
| `--exclude NOME` | Direutoriu a escluyir (repetible) |
| `self-test` | Autocomprobación ensin tocar el sistema |

## 4. Personalizar los indicadores

Crea un JSON parcial; fusiónase cola base integrada:

```json
{
  "keywords": { "high": ["el-mi-software-pirata"] },
  "domains": ["descargas-exemplo.example"],
  "scene_groups": ["EL-MI-GRUPU"]
}
```

```bash
python3 piracy_sentinel.py --indicators los_mios_indicadores.json scan .
```

Pa reducir falsos positivos, xubi'l umbral con `--min-severity medium`.

## 5. Llimitaciones

- Detecta **indicios**, non prueba de delitu. Un nome pue ser llexítimu.
- Nun descifra cifráu, nun analiza tráficu de rede y nun borra ficheros.
- Nun sustituye a un antivirus, a un EDR nin al asesoramientu xurídicu.
- Los binarios nun s'analicen pel conteníu (solo pel nome).
- La llista de dominios ye una muestra; amplíala según el to contestu.

## 6. Privacidá y cumplimientu

- L'analís ye **local**; nun s'unvia nada a Internet.
- L'historial lléese d'una **copia** y solo si l'usuariu lo pide.
- Los informes puen contener rutes y URLs: protégelos.
- Informa a les persones afeutaes y basa'l tratamientu na to normativa
  (RGPD, LPI, etc.).

## 7. Compilar executables

```bash
# Linux / macOS
./build/build_linux.sh      # o ./build/build_macos.sh
# Windows (PowerShell)
.\build\build_windows.ps1
# Tolos artefactos
./build/build_all.sh
```

Los binarios nativos pa los tres sistemes xenerar tamién en GitHub Actions
cola etiqueta `v1.0.0` (ver `.github/workflows/release.yml`).

## 8. Mirror (GitHub ↔ GitLab)

- GitHub: <https://github.com/BENDER35/piracy-sentinel>
- GitLab: <https://gitlab.com/BENDER_5000/piracy-sentinel>

```bash
./scripts/mirror-sync.sh
```

El script fai `fetch` de los dos remotos, integra los cambeos, empuxa `main` a
dambos y ye **idempotente** (si yá tán iguales, nun fai nada). Programa una
tarea (cron, Programador de xeres o `systemd --user`) cada 10 minutos. Los
workflows de CI (`.github/workflows/mirror.yml` y `.gitlab-ci.yml`) tamién
pueden espeyar en cada push si configures `GITLAB_TOKEN` y `GITHUB_TOKEN`.

## 9. Estructura del proyectu

```
piracy_sentinel.py        Motor y CLI
data/indicators.json      Base d'indicadores editable
tests/                    Pruebes unitaries
build/                    Scripts de compilación
scripts/mirror-sync.sh    Sincronización GitHub ↔ GitLab
docs/                     Notes de diseñu y seguridá
```

## 10. Llicencia

MIT © 2026 BENDER35. Ver [LICENSE](LICENSE).

La ferramienta apúrrese «tal cual», ensin garantíes. L'usu indebíu ye
responsabilidá esclusiva de quien la executa.

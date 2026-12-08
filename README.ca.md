# Piracy Sentinel · Centinela de Pirateria (català)

Eina **defensiva** d'auditoria i compliment que detecta **indicis** de pirateria
de programari i de descàrrega de material protegit pels drets d'autor en equips
i xarxes locals.

- Versió: **1.0.0**
- Llicència: **MIT**
- Requisits: **Python 3.8 o superior** (només biblioteca estàndard)
- Sistemes: **Linux, Windows i macOS**

> **Avís legal i ètic.** Aquesta eina no descarrega, no distribueix i no eludeix
> proteccions. Només analitza noms de fitxers, text i URL contra una base
> d'indicadors configurable. Feu-la servir només en equips i xarxes dels quals
> sigueu responsables o per als quals tingueu autorització expressa. Respecteu
> la privacitat i la normativa aplicable.

---

## 1. Què detecta

| Categoria | Exemples | Severitat |
|---|---|---|
| `palabra_clave` | `keygen`, `crack`, `warez`, `nulled`, `activador` | alta / mitjana / baixa |
| `patron_release` | `S01E02.1080p.x265`, `BDRip`, `WEB-DL` | mitjana |
| `grupo_escena` | `RARBG`, `YIFY`, `FitGirl`, `SKIDROW`, `ElAmigos` | alta |
| `archivo_p2p` | fitxers `.torrent`, `.nzb`, `.ed2k` | mitjana |
| `enlace_p2p` | `magnet:?xt=urn:btih:…`, `ed2k://` | alta |
| `dominio_descarga` | dominis de descàrrega directa/warez de la base | alta |
| `esquema_p2p` | `magnet:`, `torrent:`, `gnutella:` | alta |

La base d'indicadors és a [`data/indicators.json`](data/indicators.json) i es pot
editar completament. També podeu aportar el vostre fitxer amb
`--indicators ruta.json`.

## 2. Instal·lació

No necessita dependències externes.

```bash
git clone https://github.com/BENDER35/piracy-sentinel.git
cd piracy-sentinel
python3 piracy_sentinel.py self-test
```

A Windows podeu fer servir `py` en lloc de `python3`.

A la pàgina de *releases* hi ha executables preparats:

| Sistema | Artefacte |
|---|---|
| Linux x86_64 | `piracy-sentinel-1.0.0-linux-x86_64` |
| Windows x86_64 | `piracy-sentinel-1.0.0-windows-x86_64.exe` |
| macOS Intel / Apple Silicon | `piracy-sentinel-1.0.0-macos-*` |
| Qualsevol SO amb Python | `piracy_sentinel-1.0.0.pyz` |

## 3. Ús

### 3.1 Analitzar fitxers i carpetes

```bash
python3 piracy_sentinel.py scan ~/Baixades
python3 piracy_sentinel.py scan . /media/usb --exclude node_modules
python3 piracy_sentinel.py --min-severity medium scan /srv/compartit
```

### 3.2 Analitzar una URL o un domini

```bash
python3 piracy_sentinel.py url https://exemple.com/joc.torrent
python3 piracy_sentinel.py url exemple.com altre-lloc.example
```

### 3.3 Analitzar l'historial del navegador (opcional)

```bash
python3 piracy_sentinel.py history --browsers chrome,firefox,edge,brave
```

Treballa sobre una **còpia temporal** de la base de l'historial, mai sobre
l'original. Pot contenir dades personals: tracteu-les segons la vostra
normativa.

### 3.4 Formats de sortida i codis de retorn

```bash
python3 piracy_sentinel.py --format json --output informe.json scan .
python3 piracy_sentinel.py --format csv  --output informe.csv  scan .
```

| Codi | Significat |
|---|---|
| `0` | Sense troballes (o ajuda mostrada) |
| `1` | Error d'execució |
| `2` | S'han trobat indicis |

### 3.5 Opcions principals

| Opció | Descripció |
|---|---|
| `--indicators RUTA` | Base d'indicadors JSON personalitzada |
| `--min-severity {low,medium,high}` | Llindar mínim de severitat |
| `--format {text,json,csv}` | Format de sortida |
| `--output, -o RUTA` | Fitxer de sortida |
| `--no-content` | No inspeccionar el contingut dels fitxers |
| `--max-content-bytes N` | Límit de lectura per fitxer (2 MiB per defecte) |
| `--exclude NOM` | Directori a excloure (repetible) |
| `self-test` | Autocomprovació sense tocar el sistema |

## 4. Personalitzar els indicadors

Creeu un JSON parcial; es fusiona amb la base integrada:

```json
{
  "keywords": { "high": ["el-meu-programari-pirata"] },
  "domains": ["baixades-exemple.example"],
  "scene_groups": ["EL-MEU-GRUP"]
}
```

```bash
python3 piracy_sentinel.py --indicators els_meus_indicadors.json scan .
```

Per reduir falsos positius, pugeu el llindar amb `--min-severity medium`.

## 5. Limitacions

- Detecta **indicis**, no proves de delicte. Un nom pot ser legítim.
- No desxifra xifrat, no analitza trànsit de xarxa i no esborra fitxers.
- No substitueix un antivirus, un EDR ni l'assessorament jurídic.
- Els binaris no s'analitzen pel contingut (només pel nom).
- La llista de dominis és una mostra; amplieu-la segons el vostre context.

## 6. Privacitat i compliment

- L'anàlisi és **local**; no s'envia res a Internet.
- L'historial es llegeix d'una **còpia** i només si l'usuari ho demana.
- Els informes poden contenir rutes i URL: protegiu-los.
- Informeu les persones afectades i baseu el tractament en la vostra normativa
  (RGPD, LPI, etc.).

## 7. Compilar executables

```bash
# Linux / macOS
./build/build_linux.sh      # o ./build/build_macos.sh
# Windows (PowerShell)
.\build\build_windows.ps1
# Tots els artefactes
./build/build_all.sh
```

Els binaris natius per als tres sistemes també es generen a GitHub Actions amb
l'etiqueta `v1.0.0` (vegeu `.github/workflows/release.yml`).

## 8. Mirror (GitHub ↔ GitLab)

- GitHub: <https://github.com/BENDER35/piracy-sentinel>
- GitLab: <https://gitlab.com/BENDER_5000/piracy-sentinel>

```bash
./scripts/mirror-sync.sh
```

L'script fa `fetch` dels dos remots, integra els canvis, empeny `main` a tots dos
i és **idempotent** (si ja són iguals, no fa res). Programeu una tasca (cron,
Programador de tasques o `systemd --user`) cada 10 minuts. Els workflows de CI
(`.github/workflows/mirror.yml` i `.gitlab-ci.yml`) també poden mirallar a cada
push si configureu `GITLAB_TOKEN` i `GITHUB_TOKEN`.

## 9. Estructura del projecte

```
piracy_sentinel.py        Motor i CLI
data/indicators.json      Base d'indicadors editable
tests/                    Proves unitàries
build/                    Scripts de compilació
scripts/mirror-sync.sh    Sincronització GitHub ↔ GitLab
docs/                     Notes de disseny i seguretat
```

## 10. Llicència

MIT © 2026 BENDER35. Vegeu [LICENSE](LICENSE).

L'eina es proporciona «tal com és», sense garanties. L'ús indegut és
responsabilitat exclusiva de qui l'executa.

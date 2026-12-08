# Piracy Sentinel

A **defensive** audit and compliance tool that detects **signs** of software
piracy and of downloading copyright-protected material on local devices and
networks.

- Version: **1.0.0**
- License: **MIT**
- Requirements: **Python 3.8+** (standard library only)
- Platforms: **Linux, Windows and macOS**

> **Legal and ethical notice.** This tool does not download, distribute or
> circumvent protection measures. It only analyses file names, text and URLs
> against a configurable indicator set. Use it only on devices and networks you
> own or are expressly authorised to audit. Respect privacy and applicable law.

---

## 1. What it detects

| Category | Examples | Severity |
|---|---|---|
| `palabra_clave` (keyword) | `keygen`, `crack`, `warez`, `nulled`, `activator` | high / medium / low |
| `patron_release` (release pattern) | `S01E02.1080p.x265`, `BDRip`, `WEB-DL` | medium |
| `grupo_escena` (scene group) | `RARBG`, `YIFY`, `FitGirl`, `SKIDROW`, `ElAmigos` | high |
| `archivo_p2p` (P2P file) | `.torrent`, `.nzb`, `.ed2k` files | medium |
| `enlace_p2p` (P2P link) | `magnet:?xt=urn:btih:…`, `ed2k://` | high |
| `dominio_descarga` (download domain) | direct-download/warez domains in the list | high |
| `esquema_p2p` (P2P scheme) | `magnet:`, `torrent:`, `gnutella:` | high |

Indicators live in [`data/indicators.json`](data/indicators.json) and are fully
editable. You can also supply your own file with `--indicators path.json`.

## 2. Installation

No external dependencies.

```bash
git clone https://github.com/BENDER35/piracy-sentinel.git
cd piracy-sentinel
python3 piracy_sentinel.py self-test
```

On Windows use `py` instead of `python3`.

Prebuilt executables are available on the *releases* page:

| Platform | Artifact |
|---|---|
| Linux x86_64 | `piracy-sentinel-1.0.0-linux-x86_64` |
| Windows x86_64 | `piracy-sentinel-1.0.0-windows-x86_64.exe` |
| macOS Intel / Apple Silicon | `piracy-sentinel-1.0.0-macos-*` |
| Any OS with Python | `piracy_sentinel-1.0.0.pyz` |

## 3. Usage

### 3.1 Scan files and folders

```bash
python3 piracy_sentinel.py scan ~/Downloads
python3 piracy_sentinel.py scan . /media/usb --exclude node_modules
python3 piracy_sentinel.py --min-severity medium scan /srv/share
```

### 3.2 Check a URL or domain

```bash
python3 piracy_sentinel.py url https://example.com/game.torrent
python3 piracy_sentinel.py url example.com another-site.example
```

### 3.3 Scan browser history (optional)

```bash
python3 piracy_sentinel.py history --browsers chrome,firefox,edge,brave
```

It reads a **temporary copy** of the history database, never the original. It
may contain personal data: handle it under your privacy policy.

### 3.4 Output formats and exit codes

```bash
python3 piracy_sentinel.py --format json --output report.json scan .
python3 piracy_sentinel.py --format csv  --output report.csv  scan .
```

| Code | Meaning |
|---|---|
| `0` | No findings (or help shown) |
| `1` | Runtime error |
| `2` | Findings detected |

### 3.5 Main options

| Option | Description |
|---|---|
| `--indicators PATH` | Custom JSON indicator set |
| `--min-severity {low,medium,high}` | Minimum severity threshold |
| `--format {text,json,csv}` | Output format |
| `--output, -o PATH` | Output file |
| `--no-content` | Do not inspect file contents |
| `--max-content-bytes N` | Per-file read limit (2 MiB default) |
| `--exclude NAME` | Directory to skip (repeatable) |
| `self-test` | Self-check without touching the system |

## 4. Customising indicators

Create a partial JSON; it is merged with the built-in set:

```json
{
  "keywords": { "high": ["my-pirated-software"] },
  "domains": ["example-downloads.example"],
  "scene_groups": ["MY-GROUP"]
}
```

```bash
python3 piracy_sentinel.py --indicators my_indicators.json scan .
```

Raise the threshold with `--min-severity medium` to reduce false positives.

## 5. Limitations

- It detects **signs**, not proof of an offence. A name may be legitimate.
- It does not break encryption, inspect network traffic or delete files.
- It is not a replacement for antivirus, EDR or legal advice.
- Binaries are matched by name only, not by content.
- The domain list is a sample; extend it for your context.

## 6. Privacy and compliance

- Analysis is **local**; nothing is sent to the Internet.
- History is read from a **copy**, only when the user asks.
- Reports may contain paths and URLs: protect them.
- Inform affected people and ground the processing in your law
  (GDPR, national copyright acts, etc.).

## 7. Building executables

```bash
# Linux / macOS
./build/build_linux.sh      # or ./build/build_macos.sh
# Windows (PowerShell)
.\build\build_windows.ps1
# All artifacts
./build/build_all.sh
```

Native binaries for all three systems are also produced by GitHub Actions on
the `v1.0.0` tag (see `.github/workflows/release.yml`).

## 8. Mirror (GitHub ↔ GitLab)

- GitHub: <https://github.com/BENDER35/piracy-sentinel>
- GitLab: <https://gitlab.com/BENDER_5000/piracy-sentinel>

```bash
./scripts/mirror-sync.sh
```

The script fetches both remotes, merges, pushes `main` to both and is
**idempotent** (does nothing when they already match). Schedule it with cron,
Task Scheduler or a `systemd --user` timer every 10 minutes. CI workflows
(`.github/workflows/mirror.yml` and `.gitlab-ci.yml`) can also mirror on each
push once `GITLAB_TOKEN` and `GITHUB_TOKEN` are configured.

## 9. Project layout

```
piracy_sentinel.py        Engine and CLI
data/indicators.json      Editable indicator set
tests/                    Unit tests
build/                    Build scripts
scripts/mirror-sync.sh    GitHub ↔ GitLab sync
docs/                     Design and security notes
```

## 10. License

MIT © 2026 BENDER35. See [LICENSE](LICENSE).

Provided “as is”, without warranty. Misuse is the sole responsibility of the
person running it.

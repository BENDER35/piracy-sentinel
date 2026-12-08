#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Piracy Sentinel / Centinela de Piratería
========================================

Herramienta defensiva de auditoría y cumplimiento (compliance) que detecta
INDICIOS de piratería de software y de descarga de material protegido por
derechos de autor en un equipo o red local.

No descarga, no distribuye y no elude protecciones: sólo analiza nombres de
ficheros, texto y URLs contra una base de indicadores configurable para que
una organización, un centro educativo o una familia pueda revisar y limpiar
sus equipos.

Uso rápido:
    python3 piracy_sentinel.py scan ./Descargas
    python3 piracy_sentinel.py url https://ejemplo.com/archivo.torrent
    python3 piracy_sentinel.py history --browsers chrome,firefox
    python3 piracy_sentinel.py self-test

Licencia: MIT. Consulte README.md.
"""

from __future__ import annotations

import argparse
import csv
import datetime as _dt
import io
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import urllib.parse
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple

__version__ = "1.0.0"
APP_NAME = "Piracy Sentinel"
APP_NAME_ES = "Centinela de Piratería"

SEVERITY_ORDER = {"low": 1, "medium": 2, "high": 3}
SEVERITY_LABEL = {"low": "BAJA", "medium": "MEDIA", "high": "ALTA"}

DEFAULT_MAX_CONTENT_BYTES = 2 * 1024 * 1024  # 2 MiB por fichero
DEFAULT_EXCLUDES = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv", "site-packages"}

BUILTIN_INDICATORS: Dict[str, Any] = {
    "version": "1.0",
    "description": "Base de indicadores de ejemplo. Amplíela según su organización.",
    "keywords": {
        "high": [
            "keygen", "crack", "cracked", "warez", "nulled", "activador", "activación permanente",
            "serial key", "licencia gratis", "pirated", "pirata", "software pirata",
            "bypass licencia", "parche de licencia",
        ],
        "medium": [
            "repack", "precracked", "pre-cracked", "torrent", "serial", "loader", "no-dvd", "nodvd",
            "portable full", "full version", "versión completa", "descarga directa",
        ],
        "low": [
            "gratis", "free download", "descargar gratis", "download free", "mega", "mediafire",
            "drive.google", "magnet",
        ],
    },
    "release_patterns": [
        r"(?i)\bS\d{1,2}E\d{1,2}\b",
        r"(?i)\b(2160p|1080p|720p|480p)\b.*\b(x264|x265|h264|h265|hevc|av1)\b",
        r"(?i)\b(BDRip|BRRip|WEB-?DL|WEBRip|HDTS|HDCAM|DVDRip|REMUX)\b",
        r"(?i)\b(x264|x265|HEVC|AAC|DTS|AC3)\b[-.]\w{2,}",
    ],
    "scene_groups": [
        "RARBG", "YIFY", "YTS", "FGT", "FitGirl", "CODEX", "PLAZA", "SKIDROW",
        "RELOADED", "EMPRESS", "DODI", "ElAmigos", "TENOKE", "RUNE", "FLT", "TiNYiSO",
    ],
    "extensions": [".torrent", ".nzb", ".magnet", ".ed2k"],
    "p2p_schemes": ["magnet:", "ed2k://", "gnutella:", "torrent:"],
    "domains": [
        "thepiratebay.org", "thepiratebay10.org", "1337x.to", "1337x.st", "rarbg.to",
        "yts.mx", "yts.am", "eztv.re", "eztv.wf",
        "fitgirl-repacks.site", "fitgirl-repacks.to", "dodi-repacks.site",
        "steamunlocked.net", "steamunlocked.online", "igg-games.com", "oceanofgames.com",
        "cracked-games.org", "gamepciso.com", "skidrowreloaded.com", "ovagames.com",
        "elamigos.site", "elamigos-games.com", "worldsrc.org", "gamestorrents.com",
        "getintopc.com", "filecr.com", "nulled.to", "cracked.to", "crackingcity.com",
        "serialkey.net", "serialkeysfree.com", "keygenguru.com",
        "libgen.is", "libgen.rs", "libgen.li", "z-lib.io", "zlibrary.to", "annas-archive.org",
        "sci-hub.se", "sci-hub.st", "sci-hub.ru",
        "vegamovies.com", "vegamovies.nl", "9xmovies.biz", "filmyzilla.com", "tamilrockers.ws",
        "soap2day.to", "soap2day.rs", "primewire.li", "putlocker.vip",
        "mp3download.to", "mp3juices.cc", "ytmp3.cc", "ssyoutube.com",
        "rutracker.org", "nnmclub.to", "kickass.to", "katcr.co", "limetorrents.lol",
        "torrentz2.eu", "zooqle.com", "magnetdl.com", "glodls.to", "torrentgalaxy.to",
    ],
    "content_markers": [
        "magnet:?xt=urn:btih:",
        "ed2k://|file|",
        "urn:btih:",
    ],
}

TEXT_EXTENSIONS = {
    ".txt", ".log", ".md", ".html", ".htm", ".json", ".xml", ".csv", ".ini", ".cfg",
    ".conf", ".yaml", ".yml", ".url", ".webloc", ".desktop", ".bat", ".cmd", ".sh",
    ".ps1", ".py", ".js", ".nfo", ".m3u", ".m3u8", ".srt", ".sub",
}


# ---------------------------------------------------------------------------
# Modelo de datos
# ---------------------------------------------------------------------------

@dataclass
class Finding:
    source: str
    category: str
    indicator: str
    severity: str
    detail: str
    line: Optional[int] = None
    suggestion: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ScanStats:
    files_scanned: int = 0
    dirs_scanned: int = 0
    bytes_inspected: int = 0
    skipped: int = 0
    errors: int = 0


@dataclass
class Report:
    app: str = APP_NAME
    version: str = __version__
    generated_at: str = ""
    target: str = ""
    mode: str = "scan"
    indicators_version: str = "1.0"
    stats: ScanStats = field(default_factory=ScanStats)
    findings: List[Finding] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)

    def summary(self) -> Dict[str, int]:
        out = {"high": 0, "medium": 0, "low": 0, "total": len(self.findings)}
        for f in self.findings:
            out[f.severity] = out.get(f.severity, 0) + 1
        return out

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["summary"] = self.summary()
        return data


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------

def _now_iso() -> str:
    return _dt.datetime.now().astimezone().replace(microsecond=0).isoformat()


def load_indicators(path: Optional[str]) -> Dict[str, Any]:
    """Carga la base de indicadores. Si falla, devuelve la integrada."""
    if not path:
        return BUILTIN_INDICATORS
    p = Path(path)
    try:
        with p.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            raise ValueError("El JSON raíz debe ser un objeto.")
        # Fusiona con los valores por defecto para tolerar bases parciales.
        # Los diccionarios se combinan y las listas se concatenan sin duplicar,
        # de modo que un fichero parcial sólo añade indicadores.
        merged = json.loads(json.dumps(BUILTIN_INDICATORS))
        return _deep_merge(merged, data)
    except Exception as exc:  # noqa: BLE001
        print(f"[aviso] No se pudo cargar '{path}': {exc}. Se usa la base integrada.", file=sys.stderr)
        return BUILTIN_INDICATORS


def _deep_merge(base: Any, extra: Any) -> Any:
    """Combina ``extra`` sobre ``base`` sin perder los valores integrados."""
    if isinstance(base, dict) and isinstance(extra, dict):
        out = dict(base)
        for key, value in extra.items():
            out[key] = _deep_merge(out.get(key), value) if key in out else value
        return out
    if isinstance(base, list) and isinstance(extra, list):
        out: List[Any] = []
        for item in list(base) + list(extra):
            if item not in out:
                out.append(item)
        return out
    return extra


def _flatten(value: Any) -> List[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        out: List[str] = []
        for v in value.values():
            out.extend(_flatten(v))
        return out
    if isinstance(value, (list, tuple, set)):
        out = []
        for v in value:
            out.extend(_flatten(v))
        return out
    return []


def _severity_from_keywords(keywords: Dict[str, Any], word: str) -> str:
    low = word.lower()
    for sev in ("high", "medium", "low"):
        for kw in _flatten(keywords.get(sev, [])):
            if kw.lower() == low:
                return sev
    return "low"


def _compile_patterns(patterns: Sequence[str]) -> List[re.Pattern]:
    out = []
    for pat in patterns:
        try:
            out.append(re.compile(pat))
        except re.error:
            continue
    return out


def _is_probably_text(path: Path) -> bool:
    if path.suffix.lower() in TEXT_EXTENSIONS:
        return True
    try:
        with path.open("rb") as fh:
            chunk = fh.read(4096)
    except OSError:
        return False
    if b"\x00" in chunk:
        return False
    return True


def _iter_files(root: Path, excludes: set, stats: ScanStats) -> Iterator[Path]:
    if root.is_file():
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = [d for d in dirnames if d not in excludes and not d.startswith(".Trash")]
        stats.dirs_scanned += 1
        for name in filenames:
            p = Path(dirpath) / name
            try:
                if p.is_symlink() and not p.exists():
                    stats.skipped += 1
                    continue
            except OSError:
                stats.skipped += 1
                continue
            yield p


def _shorten(text: str, limit: int = 160) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


# ---------------------------------------------------------------------------
# Motor de análisis
# ---------------------------------------------------------------------------

class Sentinel:
    def __init__(self, indicators: Dict[str, Any], min_severity: str = "low",
                 scan_content: bool = True, max_content_bytes: int = DEFAULT_MAX_CONTENT_BYTES):
        self.ind = indicators
        self.min_severity = SEVERITY_ORDER.get(min_severity, 1)
        self.scan_content = scan_content
        self.max_content_bytes = max_content_bytes

        self.keywords: Dict[str, List[str]] = {
            sev: [str(x) for x in _flatten(indicators.get("keywords", {}).get(sev, []))]
            for sev in ("high", "medium", "low")
        }
        self.release_patterns = _compile_patterns(_flatten(indicators.get("release_patterns", [])))
        self.scene_groups = [str(x) for x in _flatten(indicators.get("scene_groups", []))]
        self.extensions = {str(x).lower() for x in _flatten(indicators.get("extensions", []))}
        self.p2p_schemes = [str(x).lower() for x in _flatten(indicators.get("p2p_schemes", []))]
        self.content_markers = [str(x).lower() for x in _flatten(indicators.get("content_markers", []))]
        self.domains = [str(x).lower().strip(".") for x in _flatten(indicators.get("domains", []))]
        self._domain_res = [self._domain_regex(d) for d in self.domains]

    @staticmethod
    def _domain_regex(domain: str) -> Optional[re.Pattern]:
        try:
            return re.compile(r"(?i)(?:^|[^a-z0-9.-])" + re.escape(domain) + r"(?:$|[^a-z0-9.-])")
        except re.error:
            return None

    # -- heurísticas de nombre ------------------------------------------------
    def analyze_name(self, path: Path, source: str) -> List[Finding]:
        findings: List[Finding] = []
        name = path.name
        lower = name.lower()

        for ext in self.extensions:
            if lower.endswith(ext):
                findings.append(Finding(
                    source=source, category="archivo_p2p", indicator=ext,
                    severity="medium", detail=f"Fichero con extensión típica de enlaces P2P: {name}",
                    suggestion="Verifique el origen. Los ficheros .torrent/.nzb suelen enlazar a contenido protegido.",
                ))
                break

        for sev in ("high", "medium", "low"):
            for kw in self.keywords[sev]:
                if kw and kw.lower() in lower:
                    findings.append(Finding(
                        source=source, category="palabra_clave", indicator=kw,
                        severity=sev, detail=f"El nombre contiene «{kw}»: {name}",
                        suggestion="Confirme la licencia del software o del material antes de usarlo.",
                    ))

        for pat in self.release_patterns:
            m = pat.search(name)
            if m:
                findings.append(Finding(
                    source=source, category="patron_release", indicator=m.group(0),
                    severity="medium", detail=f"Patrón de «release» de escena en el nombre: {name}",
                    suggestion="Compruebe si el material tiene autorización de distribución.",
                ))

        for group in self.scene_groups:
            if re.search(r"(?i)(?:^|[\[.\-_ ])" + re.escape(group) + r"(?:$|[\] .\-_])", name):
                findings.append(Finding(
                    source=source, category="grupo_escena", indicator=group,
                    severity="high", detail=f"Etiqueta de grupo de publicación no oficial: {group}",
                    suggestion="Los grupos de escena distribuyen habitualmente material sin licencia.",
                ))
        return findings

    # -- contenido ------------------------------------------------------------
    def analyze_text(self, text: str, source: str) -> List[Finding]:
        findings: List[Finding] = []
        low = text.lower()

        for marker in self.content_markers:
            if marker in low:
                findings.append(Finding(
                    source=source, category="enlace_p2p", indicator=marker,
                    severity="high", detail="Enlace magnético/eDonkey detectado en el contenido.",
                    suggestion="Elimine el enlace; apunta a redes de intercambio de material protegido.",
                ))

        for scheme in self.p2p_schemes:
            if scheme in low and scheme not in [f.indicator for f in findings]:
                # Evita duplicar magnet: si ya lo detectó content_markers.
                if scheme.rstrip(":") in ("magnet", "ed2k") and any(
                    f.category == "enlace_p2p" for f in findings
                ):
                    continue
                findings.append(Finding(
                    source=source, category="esquema_p2p", indicator=scheme,
                    severity="high", detail=f"Esquema de red P2P detectado: {scheme}",
                    suggestion="Revise el documento y elimine el enlace.",
                ))

        for domain, rx in zip(self.domains, self._domain_res):
            if rx is None:
                continue
            if rx.search(text):
                findings.append(Finding(
                    source=source, category="dominio_descarga", indicator=domain,
                    severity="high", detail=f"Referencia a dominio de descarga no autorizada: {domain}",
                    suggestion="Bloquee el dominio y documente el hallazgo.",
                ))

        for sev in ("high", "medium", "low"):
            for kw in self.keywords[sev]:
                if not kw:
                    continue
                m = re.search(r"(?i)(?<!\w)" + re.escape(kw) + r"(?!\w)", text)
                if m:
                    line = text.count("\n", 0, m.start()) + 1
                    findings.append(Finding(
                        source=source, category="palabra_clave_texto", indicator=kw,
                        severity=sev, detail=f"Texto con «{kw}» cerca de: {_shorten(text[max(0, m.start()-40):m.end()+40])}",
                        line=line,
                        suggestion="Revise el contexto; puede tratarse de una oferta de software sin licencia.",
                    ))
        return findings

    def analyze_file(self, path: Path, stats: ScanStats) -> List[Finding]:
        source = str(path)
        findings = self.analyze_name(path, source)
        stats.files_scanned += 1

        if not self.scan_content:
            return findings
        if path.suffix.lower() in {".exe", ".dll", ".so", ".dylib", ".bin", ".iso", ".img",
                                   ".mp4", ".mkv", ".avi", ".mp3", ".flac", ".zip", ".rar",
                                   ".7z", ".gz", ".tar", ".png", ".jpg", ".jpeg", ".gif",
                                   ".webp", ".pdf", ".docx", ".xlsx", ".pptx"}:
            return findings
        try:
            if path.stat().st_size > self.max_content_bytes:
                stats.skipped += 1
                return findings
            if not _is_probably_text(path):
                stats.skipped += 1
                return findings
            with path.open("r", encoding="utf-8", errors="ignore") as fh:
                text = fh.read(self.max_content_bytes)
        except OSError:
            stats.errors += 1
            return findings
        stats.bytes_inspected += len(text)
        findings.extend(self.analyze_text(text, source))
        return findings

    # -- URL ------------------------------------------------------------------
    def analyze_url(self, url: str) -> List[Finding]:
        findings: List[Finding] = []
        raw = url.strip()
        parsed = urllib.parse.urlparse(raw if "://" in raw else "http://" + raw)
        host = (parsed.hostname or "").lower().strip(".")
        full = raw.lower()

        if not host:
            return [Finding(source=raw, category="url_invalida", indicator="", severity="low",
                            detail="No se pudo extraer un dominio de la URL.")]

        for domain in self.domains:
            if host == domain or host.endswith("." + domain):
                findings.append(Finding(
                    source=raw, category="dominio_descarga", indicator=domain, severity="high",
                    detail=f"El dominio «{host}» figura en la base de dominios de descarga no autorizada.",
                    suggestion="No acceda al recurso y bloquee el dominio en el filtrado DNS/proxy.",
                ))
                break

        for scheme in self.p2p_schemes:
            if full.startswith(scheme):
                findings.append(Finding(
                    source=raw, category="esquema_p2p", indicator=scheme, severity="high",
                    detail="La URL usa un esquema de red P2P.",
                    suggestion="No abra el enlace.",
                ))

        for ext in self.extensions:
            if parsed.path.lower().endswith(ext):
                findings.append(Finding(
                    source=raw, category="archivo_p2p", indicator=ext, severity="medium",
                    detail=f"La URL apunta a un fichero {ext}.",
                    suggestion="Verifique la legitimidad del recurso antes de descargarlo.",
                ))

        for sev in ("high", "medium", "low"):
            for kw in self.keywords[sev]:
                if kw and re.search(r"(?i)(?<!\w)" + re.escape(kw) + r"(?!\w)", urllib.parse.unquote(parsed.path + " " + parsed.query)):
                    findings.append(Finding(
                        source=raw, category="palabra_clave_url", indicator=kw, severity=sev,
                        detail=f"La URL contiene «{kw}».",
                        suggestion="Compruebe la licencia del contenido.",
                    ))
        return findings

    def _keep(self, findings: Iterable[Finding]) -> List[Finding]:
        return [f for f in findings if SEVERITY_ORDER.get(f.severity, 1) >= self.min_severity]


# ---------------------------------------------------------------------------
# Historial de navegadores (opcional, sólo lectura sobre una copia)
# ---------------------------------------------------------------------------

BROWSER_PROFILES = {
    "chrome": [
        "~/.config/google-chrome/Default/History",
        "~/Library/Application Support/Google/Chrome/Default/History",
        "~/AppData/Local/Google/Chrome/User Data/Default/History",
    ],
    "chromium": [
        "~/.config/chromium/Default/History",
        "~/Library/Application Support/Chromium/Default/History",
    ],
    "edge": [
        "~/.config/microsoft-edge/Default/History",
        "~/Library/Application Support/Microsoft Edge/Default/History",
        "~/AppData/Local/Microsoft/Edge/User Data/Default/History",
    ],
    "brave": [
        "~/.config/BraveSoftware/Brave-Browser/Default/History",
        "~/Library/Application Support/BraveSoftware/Brave-Browser/Default/History",
        "~/AppData/Local/BraveSoftware/Brave-Browser/User Data/Default/History",
    ],
    "firefox": [
        "~/.mozilla/firefox/*/places.sqlite",
        "~/Library/Application Support/Firefox/Profiles/*/places.sqlite",
        "~/AppData/Roaming/Mozilla/Firefox/Profiles/*/places.sqlite",
    ],
}


def _expand_glob(pattern: str) -> List[Path]:
    return sorted(Path(p).expanduser() for p in __import__("glob").glob(os.path.expanduser(pattern)))


def scan_browser_history(sentinel: Sentinel, browsers: Sequence[str]) -> Tuple[List[Finding], List[str]]:
    """Lee una copia de la base de historial y devuelve hallazgos.

    No modifica la base original. Sólo se ejecuta si el usuario lo pide.
    """
    findings: List[Finding] = []
    notes: List[str] = []
    for browser in browsers:
        key = browser.lower().strip()
        patterns = BROWSER_PROFILES.get(key)
        if not patterns:
            notes.append(f"Navegador no soportado: {browser}")
            continue
        dbs: List[Path] = []
        for pattern in patterns:
            dbs.extend(_expand_glob(pattern))
        if not dbs:
            notes.append(f"No se encontró perfil de {key}.")
            continue
        for db in dbs:
            if not db.exists() or db.stat().st_size == 0:
                continue
            tmp = Path(tempfile.mkdtemp(prefix="psentinel_")) / "History"
            try:
                shutil.copy2(db, tmp)
                con = sqlite3.connect(f"file:{tmp}?mode=ro", uri=True)
                try:
                    if key == "firefox":
                        rows = con.execute(
                            "SELECT url, title, last_visit_date FROM moz_places "
                            "WHERE url IS NOT NULL ORDER BY last_visit_date DESC LIMIT 50000"
                        ).fetchall()
                    else:
                        rows = con.execute(
                            "SELECT url, title, last_visit_time FROM urls "
                            "WHERE url IS NOT NULL ORDER BY last_visit_time DESC LIMIT 50000"
                        ).fetchall()
                finally:
                    con.close()
                notes.append(f"{key}: {db} ({len(rows)} entradas analizadas)")
                for url, title, _ts in rows:
                    if not url:
                        continue
                    for f in sentinel.analyze_url(url):
                        f.detail = f"{f.detail} Título: {_shorten(str(title or ''), 80)}"
                        findings.append(f)
            except Exception as exc:  # noqa: BLE001
                notes.append(f"{key}: no se pudo leer {db}: {exc}")
            finally:
                shutil.rmtree(tmp.parent, ignore_errors=True)
    return findings, notes


# ---------------------------------------------------------------------------
# Salida
# ---------------------------------------------------------------------------

def print_text_report(report: Report, use_color: Optional[bool] = None) -> None:
    if use_color is None:
        use_color = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None
    colors = {"high": "\033[91m", "medium": "\033[93m", "low": "\033[96m"}
    reset = "\033[0m"
    bold = "\033[1m"

    def c(sev: str, text: str) -> str:
        return f"{colors.get(sev, '')}{text}{reset}" if use_color else text

    print(f"\n{bold}{APP_NAME} v{report.version}{reset} — {APP_NAME_ES}")
    print(f"Fecha: {report.generated_at}")
    print(f"Objetivo: {report.target}")
    print(f"Modo: {report.mode} | Indicadores v{report.indicators_version}")
    print("-" * 64)
    s = report.summary()
    print(f"Hallazgos: {s['total']}  (alta={s['high']}, media={s['medium']}, baja={s['low']})")
    print(f"Ficheros analizados: {report.stats.files_scanned} | Directorios: {report.stats.dirs_scanned} "
          f"| Bytes de texto: {report.stats.bytes_inspected} | Omitidos: {report.stats.skipped}")

    if not report.findings:
        print("\n✅ No se han encontrado indicios con el umbral configurado.")
    else:
        print()
        for i, f in enumerate(sorted(report.findings,
                                     key=lambda x: (-SEVERITY_ORDER.get(x.severity, 0), x.source)), 1):
            loc = f.source + (f":{f.line}" if f.line else "")
            print(f"{i}. [{c(f.severity, SEVERITY_LABEL.get(f.severity, f.severity))}] "
                  f"{f.category} · {f.indicator}")
            print(f"   {loc}")
            print(f"   {f.detail}")
            if f.suggestion:
                print(f"   ↳ {f.suggestion}")

    if report.notes:
        print("\nNotas:")
        for n in report.notes:
            print(f" - {n}")

    print("\nAviso: esta herramienta detecta INDICIOS y no constituye asesoramiento jurídico.")
    print("Verifique siempre el contexto y respete la privacidad y la normativa aplicable.\n")


def write_json(report: Report, path: Optional[str]) -> None:
    payload = json.dumps(report.to_dict(), ensure_ascii=False, indent=2)
    if path:
        Path(path).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)


def write_csv(report: Report, path: Optional[str]) -> None:
    fields = ["source", "category", "indicator", "severity", "detail", "line", "suggestion"]
    if path:
        fh = open(path, "w", encoding="utf-8", newline="")
        close = True
    else:
        fh = sys.stdout
        close = False
    try:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for f in report.findings:
            writer.writerow({k: getattr(f, k) for k in fields})
    finally:
        if close:
            fh.close()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="piracy_sentinel.py",
        description=f"{APP_NAME} — detector defensivo de indicios de piratería de software "
                    "y descarga de material protegido. No descarga ni distribuye contenido.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Ejemplos:\n"
               "  %(prog)s scan ~/Descargas\n"
               "  %(prog)s scan . --format json --output informe.json\n"
               "  %(prog)s url https://ejemplo.com/juego.torrent\n"
               "  %(prog)s history --browsers chrome,firefox\n"
               "  %(prog)s self-test\n",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    p.add_argument("--indicators", help="Ruta a un JSON de indicadores personalizado.")
    p.add_argument("--min-severity", choices=["low", "medium", "high"], default="low",
                   help="Umbral mínimo para mostrar hallazgos (por defecto: low).")
    p.add_argument("--format", choices=["text", "json", "csv"], default="text",
                   help="Formato de salida (por defecto: text).")
    p.add_argument("--output", "-o", help="Fichero de salida. Si se omite, se escribe en stdout.")
    p.add_argument("--no-content", action="store_true", help="No inspeccionar el contenido de los ficheros.")
    p.add_argument("--max-content-bytes", type=int, default=DEFAULT_MAX_CONTENT_BYTES,
                   help="Tamaño máximo de texto a leer por fichero.")
    p.add_argument("--exclude", action="append", default=[],
                   help="Nombre de directorio a excluir (repetible).")

    sub = p.add_subparsers(dest="command")

    sp = sub.add_parser("scan", help="Analiza ficheros y directorios.")
    sp.add_argument("paths", nargs="+", help="Rutas a analizar.")

    up = sub.add_parser("url", help="Analiza una o varias URLs o dominios.")
    up.add_argument("urls", nargs="+", help="URLs o dominios a comprobar.")

    hp = sub.add_parser("history", help="Analiza el historial de navegadores (sólo lectura).")
    hp.add_argument("--browsers", default="chrome,firefox,edge,brave,chromium",
                    help="Lista separada por comas: chrome,chromium,edge,brave,firefox.")

    sub.add_parser("self-test", help="Ejecuta una autocomprobación sin tocar el sistema.")
    return p


def cmd_scan(args: argparse.Namespace, sentinel: Sentinel, report: Report) -> int:
    excludes = set(DEFAULT_EXCLUDES) | set(args.exclude)
    for raw in args.paths:
        path = Path(raw).expanduser()
        if not path.exists():
            print(f"[error] No existe: {path}", file=sys.stderr)
            report.stats.errors += 1
            continue
        for file in _iter_files(path, excludes, report.stats):
            try:
                report.findings.extend(sentinel._keep(sentinel.analyze_file(file, report.stats)))
            except Exception as exc:  # noqa: BLE001
                report.stats.errors += 1
                print(f"[aviso] {file}: {exc}", file=sys.stderr)
    return 0


def cmd_url(args: argparse.Namespace, sentinel: Sentinel, report: Report) -> int:
    for url in args.urls:
        report.findings.extend(sentinel._keep(sentinel.analyze_url(url)))
        report.stats.files_scanned += 0
    return 0


def cmd_history(args: argparse.Namespace, sentinel: Sentinel, report: Report) -> int:
    browsers = [b for b in args.browsers.split(",") if b.strip()]
    findings, notes = scan_browser_history(sentinel, browsers)
    report.findings.extend(sentinel._keep(findings))
    report.notes.extend(notes)
    return 0


def cmd_self_test() -> int:
    ind = load_indicators(None)
    s = Sentinel(ind, min_severity="low")
    checks: List[Tuple[str, bool]] = []

    def check(name: str, cond: bool) -> None:
        checks.append((name, bool(cond)))
        print(("  ✅ " if cond else "  ❌ ") + name)

    print(f"Autocomprobación de {APP_NAME} {__version__}")
    check("Detecta 'keygen' en nombre de fichero",
          any(f.indicator == "keygen" for f in s.analyze_name(Path("Photoshop_Keygen.exe"), "test")))
    check("Detecta extensión .torrent",
          any(f.category == "archivo_p2p" for f in s.analyze_name(Path("pelicula.torrent"), "test")))
    check("Detecta enlace magnet",
          any(f.category == "enlace_p2p" for f in s.analyze_text("magnet:?xt=urn:btih:abc", "test")))
    check("Detecta dominio de descarga",
          any(f.category == "dominio_descarga" for f in s.analyze_url("https://fitgirl-repacks.site/x")))
    check("Detecta patrón de release",
          any(f.category == "patron_release" for f in s.analyze_name(Path("Show.S01E02.1080p.x265.mkv"), "test")))
    check("No marca un fichero limpio",
          not s.analyze_name(Path("informe_final.pdf"), "test"))
    check("Genera informe JSON válido", isinstance(json.loads(json.dumps(Report().to_dict())), dict))

    ok = all(c for _, c in checks)
    print("\nResultado:", "TODO CORRECTO" if ok else "FALLOS DETECTADOS")
    return 0 if ok else 1


def _configure_console() -> None:
    """Evita UnicodeEncodeError en consolas Windows (cp1252) y activa UTF-8."""
    if os.name != "nt":
        return
    try:
        import ctypes
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        ctypes.windll.kernel32.SetConsoleCP(65001)
    except Exception:
        pass
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def main(argv: Optional[Sequence[str]] = None) -> int:
    _configure_console()
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "self-test":
        return cmd_self_test()
    if args.command is None:
        parser.print_help()
        return 0

    indicators = load_indicators(args.indicators)
    sentinel = Sentinel(
        indicators,
        min_severity=args.min_severity,
        scan_content=not args.no_content,
        max_content_bytes=args.max_content_bytes,
    )
    report = Report(
        generated_at=_now_iso(),
        target=", ".join(args.paths if args.command == "scan" else
                         args.urls if args.command == "url" else [args.browsers]),
        mode=args.command,
        indicators_version=str(indicators.get("version", "custom")),
    )

    if args.command == "scan":
        cmd_scan(args, sentinel, report)
    elif args.command == "url":
        cmd_url(args, sentinel, report)
    elif args.command == "history":
        cmd_history(args, sentinel, report)

    if args.format == "json":
        write_json(report, args.output)
    elif args.format == "csv":
        write_csv(report, args.output)
    else:
        print_text_report(report)

    return 2 if report.findings else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrumpido por el usuario.", file=sys.stderr)
        sys.exit(130)

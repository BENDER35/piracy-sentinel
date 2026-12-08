# -*- coding: utf-8 -*-
"""Pruebas unitarias de Piracy Sentinel (sólo biblioteca estándar).

Ejecutar:
    python3 -m unittest discover -s tests -v
"""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import piracy_sentinel as ps  # noqa: E402


class TestIndicators(unittest.TestCase):
    def setUp(self):
        self.s = ps.Sentinel(ps.load_indicators(None), min_severity="low")

    def test_keygen_filename(self):
        findings = self.s.analyze_name(Path("Photoshop_Keygen.exe"), "x")
        self.assertTrue(any(f.category == "palabra_clave" for f in findings))
        self.assertTrue(any(f.severity == "high" for f in findings))

    def test_torrent_extension(self):
        findings = self.s.analyze_name(Path("movie.torrent"), "x")
        self.assertTrue(any(f.category == "archivo_p2p" for f in findings))

    def test_release_pattern(self):
        findings = self.s.analyze_name(Path("Show.S01E02.1080p.x265.mkv"), "x")
        self.assertTrue(any(f.category == "patron_release" for f in findings))

    def test_scene_group(self):
        findings = self.s.analyze_name(Path("Game-RARBG.iso"), "x")
        self.assertTrue(any(f.category == "grupo_escena" for f in findings))

    def test_clean_file(self):
        self.assertEqual(self.s.analyze_name(Path("informe_anual.pdf"), "x"), [])

    def test_magnet_content(self):
        findings = self.s.analyze_text("magnet:?xt=urn:btih:deadbeef", "x")
        self.assertTrue(any(f.category == "enlace_p2p" for f in findings))

    def test_domain_in_text(self):
        findings = self.s.analyze_text("mira https://fitgirl-repacks.site/juego", "x")
        self.assertTrue(any(f.category == "dominio_descarga" for f in findings))

    def test_domain_url(self):
        findings = self.s.analyze_url("https://fitgirl-repacks.site/juego")
        self.assertTrue(any(f.category == "dominio_descarga" for f in findings))

    def test_clean_url(self):
        self.assertEqual(self.s.analyze_url("https://python.org/downloads"), [])

    def test_p2p_url(self):
        findings = self.s.analyze_url("magnet:?xt=urn:btih:abc")
        self.assertTrue(any(f.category == "esquema_p2p" for f in findings))

    def test_min_severity_filters(self):
        s = ps.Sentinel(ps.load_indicators(None), min_severity="high")
        findings = s._keep(s.analyze_name(Path("algo.torrent"), "x"))
        self.assertEqual(findings, [])


class TestScan(unittest.TestCase):
    def test_scan_directory_and_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "enlaces.txt").write_text(
                "magnet:?xt=urn:btih:abc\nhttps://fitgirl-repacks.site/x\n",
                encoding="utf-8",
            )
            (base / "Pelicula.S01E02.1080p.x265-RARBG.mkv").write_bytes(b"\x00" * 10)
            (base / "Fotoshop_Keygen.exe").write_bytes(b"\x00" * 10)
            (base / "limpio.txt").write_text("hola mundo", encoding="utf-8")

            report = ps.Report(mode="scan", target=str(base))
            s = ps.Sentinel(ps.load_indicators(None))
            for file in ps._iter_files(base, set(), report.stats):
                report.findings.extend(s.analyze_file(file, report.stats))

            cats = {f.category for f in report.findings}
            self.assertIn("enlace_p2p", cats)
            self.assertIn("dominio_descarga", cats)
            self.assertIn("grupo_escena", cats)
            self.assertGreaterEqual(report.stats.files_scanned, 4)

            payload = report.to_dict()
            self.assertEqual(payload["summary"]["total"], len(report.findings))
            json.dumps(payload)  # serializable

    def test_custom_indicators_merge(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ind.json"
            path.write_text(json.dumps({"domains": ["demo.example"]}), encoding="utf-8")
            ind = ps.load_indicators(str(path))
            self.assertIn("demo.example", ind["domains"])
            # Conserva los valores integrados
            self.assertIn("thepiratebay.org", ind["domains"])

    def test_text_detection(self):
        self.assertTrue(ps._is_probably_text(Path(__file__)))
        with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as fh:
            fh.write(b"\x00\x01\x02binary")
            name = fh.name
        try:
            self.assertFalse(ps._is_probably_text(Path(name)))
        finally:
            os.unlink(name)


if __name__ == "__main__":
    unittest.main()

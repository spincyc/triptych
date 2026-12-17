"""Exercise both PDF actions for a Spanish volume with the browser's TeX test double."""
from __future__ import annotations

import unittest

from ._cdp_drive import act, drive, wait
from .test_native_print_links import HOOK, LOADED, snap, stub
from .test_native_print_pages import ROOT, context, native


class SpanishPrintTests(unittest.TestCase):
    def test_reader_and_print_page_progress_actions_and_errors(self):
        reader = "es/reading-plans/narrative-spine-landmarks-torres-amat.html"
        identity, data = context(wasm=True, spanish_plan=True)
        route = native.print_route(identity, reader)
        landing = native.landing(identity, route, data, lang="es-US", label="Volumen del plan de lectura",
                                 reader=reader, reader_label="Leer este volumen en línea")
        action = native.reader_action(reader, route, "Generar PDF")
        head, tail = native.link_extras(reader, action)

        def page(head, body, tail):
            return ('<!doctype html><html lang="es-US"><head><meta charset="utf-8">' + head + '</head><body>'
                    + body + '<script>' + HOOK + '</script>' + tail + '</body></html>')

        responses = {
            reader: page(head, action, tail),
            route: page(landing["head_extra"], landing["html"], landing["body_extra"]),
            "shared/native-print.js": (ROOT / "src/web/browser/shared/native-print.js").read_text(),
            "shared/native-print.css": (ROOT / "src/web/browser/shared/native-print.css").read_text(),
            "shared/native-tex.js": stub("file"),
        }
        start = act("document.querySelector('[data-native-print-start]').click()")
        status = "document.querySelector('[data-native-print-status]').textContent"
        seen = drive({"responses": responses, "acts": [
            {"do": "navigate", "url": "/" + reader}, LOADED,
            act("document.querySelector('.print-actions a').click()"), wait("calls.length===1"),
            act("calls[0].bytes('Downloading original fonts and packages',1,4)"), snap("fonts"),
            act("document.querySelector('.native-print-popover__bar').getAttribute('aria-label')", "progress"),
            act("calls[0].say('Typesetting with the original TeX layout (pass 2)…')"), snap("pass"),
            act("calls[0].release()"), wait("snap().state==='ready'"), snap("ready"),
            act("document.querySelector('.print-actions a').click()"), wait("calls.length===2"),
            act("calls[1].fail()"), wait("snap().state==='error'"), snap("failed"),
            {"do": "navigate", "url": "/" + route}, LOADED,
            start, wait("calls.length===1"),
            act("calls[0].say('Starting the typesetter…')"), act(status, "started"),
            act("document.querySelector('[data-native-print-cancel]').click()"), act(status, "cancelled"),
            act("document.querySelector('[data-native-print-download]').click=()=>{}"),
            start, wait("calls.length===2"), act("calls[1].release()"),
            wait("!document.querySelector('[data-native-print-download]').hidden"), act(status, "finished"),
            act("document.querySelector('[data-native-print-download]').getAttribute('aria-label')", "download"),
        ]})
        self.assertEqual(seen["fonts"]["status"], "Descargando fuentes")
        self.assertEqual(seen["fonts"]["amount"], "1.0 de 4.0 MiB")
        self.assertEqual(seen["fonts"]["closeLabel"], "Cancelar la generación del PDF")
        self.assertEqual(seen["progress"], "Progreso de la generación del PDF")
        self.assertEqual(seen["pass"]["status"], "Componiendo · pasada 2")
        self.assertEqual(seen["ready"]["status"], "PDF listo")
        self.assertEqual(seen["ready"]["actionText"], "Guardar PDF")
        self.assertEqual(seen["ready"]["closeLabel"], "Cerrar")
        self.assertEqual(seen["ready"]["actionDownload"], native.download_name(identity, data["documents"][identity]))
        self.assertIn("No se pudo generar el PDF", seen["failed"]["status"])
        self.assertEqual(seen["failed"]["actionText"], "Ir a impresión")
        self.assertTrue(seen["failed"]["actionURL"].endswith("/" + route + "?print=1"))
        self.assertEqual(seen["started"], "Iniciando TeX")
        self.assertEqual(seen["cancelled"], "Se canceló la solicitud del PDF.")
        self.assertIn("El PDF está listo.", seen["finished"])
        self.assertEqual(seen["download"], "Descargar PDF — Hitos — Torres Amat")

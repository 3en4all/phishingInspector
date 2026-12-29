import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph

from phishing_inspector import pdf_report
from phishing_inspector.report_model import ReportModel, ReportSection


def report(value):
    return ReportModel(value, value, value, 20, value, [ReportSection(value, [{value: value}])])


class LiteralPdfTests(unittest.TestCase):
    def test_message_is_literal(self):
        style = getSampleStyleSheet()["BodyText"]
        for value in ("<b>TEST</b>", "<b>x</i>", "A & B < 2", "&lt;tag&gt;", "<img>"):
            with self.subTest(value=value):
                self.assertEqual(Paragraph(pdf_report._safe(value), style).getPlainText(), value)
        self.assertEqual(pdf_report._safe(None), "-")

    def test_all_fields_and_long_rows(self):
        data = report("A & B <b>x</i>")
        data.sections[0].items.extend([{}, {"Long": "word " * 1500}])
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "report.pdf"
            pdf_report.write_pdf_report(data, target)
            self.assertTrue(target.read_bytes().startswith(b"%PDF-"))

    def test_failed_replace_preserves_previous_file(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "report.pdf"
            target.write_bytes(b"previous")
            with patch.object(Path, "replace", side_effect=PermissionError), self.assertRaises(PermissionError):
                pdf_report.write_pdf_report(report("Hello"), target)
            self.assertEqual(target.read_bytes(), b"previous")
            self.assertEqual(list(target.parent.iterdir()), [target])

    def test_gui_reports_failure_without_message_content(self):
        from phishing_inspector import gui_app
        window = Mock()
        window._t.side_effect = lambda key, **kwargs: key
        with patch.object(gui_app.QFileDialog, "getSaveFileName", return_value=("report.pdf", "")), \
                patch.object(gui_app, "build_report_model", return_value=report("Hello")), \
                patch.object(gui_app, "write_pdf_report", side_effect=ValueError("private")), \
                patch.object(gui_app.QMessageBox, "critical") as dialog:
            gui_app.MainWindow._export_pdf(window)
        dialog.assert_called_once_with(window, "export_pdf_title", "pdf_export_error")
        window.statusBar.assert_not_called()

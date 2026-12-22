import os
import time

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtWidgets import QApplication, QMessageBox

from phishing_inspector import gui_app
from phishing_inspector.analyzer import analyze_message

from corpus import PHISHING


@pytest.fixture
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture
def warnings(monkeypatch):
    shown = []
    monkeypatch.setattr(QMessageBox, "warning", lambda parent, title, message: shown.append(message))
    return shown


def _rate_result(app, tmp_path, monkeypatch, submit):
    monkeypatch.setattr(gui_app, "submit_scan_feedback_cloud", submit)
    path = tmp_path / "message.eml"
    path.write_text(PHISHING[0].raw, encoding="utf-8")
    window = gui_app.MainWindow("pl")
    window._select_file(path)
    window._on_analysis_finished(analyze_message(path))
    window.feedback_buttons.buttons()[0].click()
    window.feedback_save_button.click()
    sending = window._t("feedback_sending")
    deadline = time.monotonic() + 5
    while window.statusBar().currentMessage() == sending and time.monotonic() < deadline:
        app.processEvents()
    return window


def _raises(**kwargs):
    raise ValueError("broken")


@pytest.mark.parametrize("submit", [lambda **kwargs: False, _raises])
def test_failed_feedback_is_reported_and_can_be_retried(app, tmp_path, monkeypatch, warnings, submit):
    window = _rate_result(app, tmp_path, monkeypatch, submit)
    assert warnings == [window._t("feedback_failed")]
    assert window.feedback_save_button.isEnabled()
    assert window.feedback_buttons.checkedButton() is not None


def test_delivered_feedback_is_confirmed(app, tmp_path, monkeypatch, warnings):
    window = _rate_result(app, tmp_path, monkeypatch, lambda **kwargs: True)
    assert window.statusBar().currentMessage() == window._t("feedback_sent")
    assert warnings == []
    assert not window.feedback_save_button.isEnabled()


@pytest.mark.parametrize("sent, expected", [(False, 1), (True, 0)])
def test_failed_app_rating_is_reported(app, monkeypatch, warnings, sent, expected):
    monkeypatch.setattr(gui_app, "submit_app_rating_cloud", lambda rating, **kwargs: sent)
    gui_app.AppRatingDialog(None, "pl")._choose_rating(5)
    assert len(warnings) == expected

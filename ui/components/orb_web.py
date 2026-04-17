from PyQt5.QtWidgets import QFrame, QVBoxLayout
from PyQt5.QtWebEngineWidgets import QWebEngineView
import os
from PyQt5.QtCore import QUrl


class OrbWeb(QFrame):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.browser = QWebEngineView()

        file_path = os.path.abspath("ui/assets/orb/index.html")
        self.browser.setUrl(QUrl.fromLocalFile(file_path))

        layout.addWidget(self.browser)
        
        self.setLayout(layout)

    def set_state(self, state):
        js = f"setState('{state}')"
        self.browser.page().runJavaScript(js)
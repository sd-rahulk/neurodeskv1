from PyQt5.QtWidgets import QWidget, QLineEdit, QVBoxLayout
from PyQt5.QtCore import Qt


class CommandPopup(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Popup)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.setFixedSize(400, 60)

        layout = QVBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Enter command...")
        self.input.setObjectName("popup_input")

        layout.addWidget(self.input)
        self.setLayout(layout)

        self.input.returnPressed.connect(self.execute)

    def execute(self):
        command = self.input.text()

        if self.parent():
            self.parent().engine.execute(command)

        self.input.clear()
        self.hide()
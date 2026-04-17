from PyQt5.QtWidgets import (
    QFrame, QLabel, QVBoxLayout, QPushButton
)
from PyQt5.QtCore import Qt


class Sidebar(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("sidebar")

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        # === Profile ===
        self.profile = QLabel("AESTHETIC_AI")
        self.profile.setObjectName("profile")
        self.profile.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.profile)

        # === Menu Items ===
        self.buttons = []

        menu_items = [
            "NEURAL_CORE",
            "ACTIVE_TASKS",
            "CONTEXT_BUFFER",
            "HISTORY",
            "SECURE_VAULT"
        ]

        for i, item in enumerate(menu_items):
            btn = QPushButton(item)
            btn.setObjectName("menu_btn")
            btn.setCheckable(True)

            if i == 0:
                btn.setChecked(True)  # default active

            btn.clicked.connect(self.handle_click)
            self.buttons.append(btn)
            layout.addWidget(btn)

        layout.addStretch()
        self.setLayout(layout)

    def handle_click(self):
        sender = self.sender()

        for btn in self.buttons:
            btn.setChecked(False)

        sender.setChecked(True)
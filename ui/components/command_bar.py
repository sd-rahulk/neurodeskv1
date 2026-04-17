from PyQt5.QtWidgets import (
    QFrame, QHBoxLayout, QPushButton, QLabel
)
from PyQt5.QtCore import Qt


class CommandBar(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("command_bar")

        layout = QHBoxLayout()
        layout.setContentsMargins(15, 10, 15, 10)
        layout.setSpacing(15)

        # === Left Icons ===
        self.globe_btn = QPushButton("🌐")
        self.screen_btn = QPushButton("🖥")
        self.wifi_btn = QPushButton("📶")

        for btn in [self.globe_btn, self.screen_btn, self.wifi_btn]:
            btn.setObjectName("dock_icon")
            btn.setFixedSize(36, 36)

        # === Right Pill Button ===
        self.gaming_btn = QPushButton("🎮 GAMING MODE")
        self.gaming_btn.setObjectName("pill_btn")
        self.gaming_btn.setFixedHeight(36)

        # === Layout ===
        layout.addStretch()
        layout.addWidget(self.globe_btn)
        layout.addWidget(self.screen_btn)
        layout.addWidget(self.wifi_btn)
        layout.addStretch()
        layout.addWidget(self.gaming_btn)
        #self.bottom_bar.wifi_btn.clicked.connect(self.toggle_mute)

        self.setLayout(layout)
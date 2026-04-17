from PyQt5.QtWidgets import (
    QFrame, QLabel, QHBoxLayout, QPushButton
)
from PyQt5.QtCore import Qt


class TopBar(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("top_bar")

        layout = QHBoxLayout()
        layout.setContentsMargins(15, 5, 15, 5)

        # === Left: Title ===
        self.title = QLabel("NEURAL_OS")
        self.title.setObjectName("title")

        # === Tabs ===
        self.system_tab = QLabel("SYSTEM")
        self.memory_tab = QLabel("MEMORY")
        self.logs_tab = QLabel("LOGS")

        for tab in [self.system_tab, self.memory_tab, self.logs_tab]:
            tab.setObjectName("tab")

        tabs_layout = QHBoxLayout()
        tabs_layout.setSpacing(20)
        tabs_layout.addWidget(self.system_tab)
        tabs_layout.addWidget(self.memory_tab)
        tabs_layout.addWidget(self.logs_tab)

        tabs_container = QFrame()
        tabs_container.setLayout(tabs_layout)

        # === Right: Buttons ===
        self.settings_btn = QPushButton("⚙")
        self.power_btn = QPushButton("⏻")

        for btn in [self.settings_btn, self.power_btn]:
            btn.setObjectName("icon_btn")
            btn.setFixedSize(32, 32)

        right_layout = QHBoxLayout()
        right_layout.setSpacing(10)
        right_layout.addWidget(self.settings_btn)
        right_layout.addWidget(self.power_btn)

        right_container = QFrame()
        right_container.setLayout(right_layout)

        # === Main Layout ===
        layout.addWidget(self.title)
        layout.addSpacing(30)
        layout.addWidget(tabs_container)
        layout.addStretch()
        layout.addWidget(right_container)

        self.setLayout(layout)
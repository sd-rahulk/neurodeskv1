from PyQt5.QtWidgets import (
    QMainWindow, QShortcut, QWidget, QVBoxLayout,
    QHBoxLayout, QFrame
)
from PyQt5.QtCore import QPropertyAnimation, QTimer, Qt
from PyQt5.QtGui import QKeySequence

from ui.components.command_bar import CommandBar
from ui.components.orb_web import OrbWeb
from ui.components.sidebar import Sidebar
from ui.components.stats_panel import StatsPanel
from ui.components.topbar import TopBar
from core.command_engine import CommandEngine
from ui.components.command_popup import CommandPopup
from voice.voice_engine import VoiceEngine


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("NeuroDesk")
        self.setGeometry(100, 100, 1200, 700)

        # Main container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main vertical layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        self.engine = CommandEngine(self)  # pass reference to UI for command execution
        self.voice = VoiceEngine(self)
        # === Top Bar ===
        self.top_bar = TopBar()
        self.top_bar.setFixedHeight(60)
        main_layout.addWidget(self.top_bar)

        # === Middle Section ===
        middle_layout = QHBoxLayout()
        middle_layout.setSpacing(10)

        # Left Panel (Stats)
        self.left_panel = StatsPanel()
        self.left_panel.setFixedWidth(200)
        middle_layout.addWidget(self.left_panel)

        # Center (Orb area)
        self.center_panel = QFrame()
        center_layout = QVBoxLayout()
        center_layout.setAlignment(Qt.AlignCenter)

        self.orb = OrbWeb()

        center_layout.addWidget(self.orb)
        self.center_panel.setLayout(center_layout)
        middle_layout.addWidget(self.center_panel, stretch=1)

        # Right Sidebar
        self.right_panel = Sidebar()
        self.right_panel.setFixedWidth(250)
        middle_layout.addWidget(self.right_panel)

        main_layout.addLayout(middle_layout)

        # === Bottom Bar ===
        self.bottom_bar = CommandBar()
        bottom_layout = QHBoxLayout()
        bottom_layout.addStretch()
        bottom_layout.addWidget(self.bottom_bar)
        bottom_layout.addStretch()

        main_layout.addLayout(bottom_layout)

        self.bottom_bar.wifi_btn.clicked.connect(self.toggle_mute)
        central_widget.setLayout(main_layout)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.command_popup = CommandPopup(self)
        self.shortcut = QShortcut(QKeySequence("Ctrl+K"), self)
        self.shortcut.activated.connect(self.show_command_popup)

        self.bottom_bar.globe_btn.clicked.connect(self.handle_voice)
        QTimer.singleShot(1000, self.startup_sequence)
    def handle_voice(self):
        command = self.voice.listen_once()

        if command:
            self.engine.execute(command)

    def startup_sequence(self):
        self.voice.speak("Hello boss, what are you up to")
        # self.voice.start_listening()

    def show_command_popup(self):
        self.command_popup.move(
            self.width()//2 - 100,
            self.height()//2 - 30
        )
        self.command_popup.setWindowOpacity(0)
        self.command_popup.show()

        self.anim = QPropertyAnimation(self.command_popup, b"windowOpacity")
        self.anim.setDuration(200)
        self.anim.setStartValue(0)
        self.anim.setEndValue(1)
        self.anim.start()

        self.command_popup.input.setFocus()

    def create_section(self, name, width=None, height=None):
        """Helper to create placeholder sections"""
        frame = QFrame()
        frame.setObjectName(name)

        frame.setStyleSheet(f"""
            QFrame#{name} {{
                background-color: #111;
                border: 1px solid #222;
                border-radius: 8px;
            }}
        """)

        if width:
            frame.setFixedWidth(width)
        if height:
            frame.setFixedHeight(height)

        return frame
    def toggle_mute(self):
        print("Mute toggled")

        if hasattr(self, "voice"):
            self.voice.toggle_mute()
from PyQt5.QtWidgets import (
    QFrame, QLabel, QVBoxLayout, QProgressBar
)
from PyQt5.QtCore import QTimer
import psutil


class StatItem(QFrame):
    def __init__(self, title, value):
        super().__init__()

        layout = QVBoxLayout()
        layout.setSpacing(5)

        self.label = QLabel(title)
        self.label.setObjectName("stat_label")

        self.value = QLabel(value)
        self.value.setObjectName("stat_value")

        self.bar = QProgressBar()
        self.bar.setObjectName("stat_bar")
        self.bar.setRange(0, 100)

        layout.addWidget(self.label)
        layout.addWidget(self.value)
        layout.addWidget(self.bar)

        self.setLayout(layout)

    def update_value(self, val, suffix="%"):
        self.value.setText(f"{int(val)}{suffix}")
        self.bar.setValue(int(val))


class StatsPanel(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("stats_panel")

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(10, 10, 10, 10)

        self.cpu = StatItem("CPU LOAD", "0%")
        self.ram = StatItem("RAM USAGE", "0%")
        self.temp = StatItem("THERMAL CORE", "--°C")

        layout.addWidget(self.cpu)
        layout.addWidget(self.ram)
        layout.addWidget(self.temp)
        layout.addStretch()

        self.setLayout(layout)

        # Timer for live updates
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(1000)

    def update_stats(self):
        cpu = psutil.cpu_percent()
        self.cpu.update_value(cpu)

        ram = psutil.virtual_memory().percent
        self.ram.update_value(ram)

        try:
            temps = psutil.sensors_temperatures()
            if temps:
                temp = list(temps.values())[0][0].current
                self.temp.update_value(temp, "°C")
            else:
                self.temp.value.setText("Not Supported")
        except:
            self.temp.value.setText("Not Supported")
import os

from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QComboBox,
                               QVBoxLayout, QHBoxLayout)
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure


class GraphWindow(QWidget):

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Graphs - Heat Transfer Simulation')
        self.setGeometry(150, 150, 850, 650)

        self.title_label = QLabel('Temperature Over Time')
        self.title_label.setObjectName('title')
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # ----- choosing what to plot -----
        self.body_label = QLabel('Body to plot:')
        self.body_combo = QComboBox()
        self.body_combo.addItem('Body 1')
        self.body_combo.addItem('Body 2')

        self.plot_button = QPushButton('Plot')
        self.plot_button.clicked.connect(self.plot_button_method)

        self.clear_button = QPushButton('Clear')
        self.clear_button.clicked.connect(self.clear_button_method)

        self.export_button = QPushButton('Export to Excel')
        self.export_button.setObjectName('export_button')
        self.export_button.clicked.connect(self.export_button_method)

        controls_layout = QHBoxLayout()
        controls_layout.addWidget(self.body_label)
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.plot_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addStretch()
        controls_layout.addWidget(self.export_button)

        # ----- the graph area -----
        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setMinimumSize(600, 400)
        self.ax = self.figure.add_subplot()

        self.toolbar = NavigationToolbar2QT(self.canvas, self)
        self.toolbar.hide()
        self.toolbar.zoom()

        self.reset_zoom_button = QPushButton('Reset Zoom')
        self.reset_zoom_button.setObjectName('small_button')
        self.reset_zoom_button.clicked.connect(self.toolbar.home)

        self.save_graph_button = QPushButton('Save Graph')
        self.save_graph_button.setObjectName('small_button')
        self.save_graph_button.clicked.connect(self.toolbar.save_figure)

        zoom_layout = QHBoxLayout()
        zoom_layout.addStretch()
        zoom_layout.addWidget(self.reset_zoom_button)
        zoom_layout.addWidget(self.save_graph_button)
        zoom_layout.addStretch()

        self.hint_label = QLabel('Drag a rectangle on the graph to zoom in.')
        self.hint_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addLayout(controls_layout)
        main_layout.addWidget(self.canvas)
        main_layout.addLayout(zoom_layout)
        main_layout.addWidget(self.hint_label)
        self.setLayout(main_layout)

    def plot_button_method(self):
        body = self.body_combo.currentText()
        time = self.main_window.time_history

        experiment = self.main_window.experiment_number
        label = f"{body} - Run {experiment}"

        red_colors = ["#dc2626", "#f97316", "#b91c1c", "#fb7185"]
        blue_colors = ["#2563eb", "#06b6d4", "#1e3a8a", "#8b5cf6"]

        index = (experiment - 1) % len(red_colors)

        if body == "Body 1":
            temperature = self.main_window.body1_temp_history
            self.ax.plot(time, temperature, color=red_colors[index], label=label)

        else:
            temperature = self.main_window.body2_temp_history
            self.ax.plot(time, temperature, color=blue_colors[index], label=label)

        self.ax.set_title("Heat Transfer")
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")

        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)

        self.ax.legend()
        self.canvas.draw()

    def clear_button_method(self):
        self.ax.clear()
        self.canvas.draw()

    def export_button_method(self):
        filename = "data.csv"

        time = self.main_window.time_history
        temp1 = self.main_window.body1_temp_history
        temp2 = self.main_window.body2_temp_history

        with open(filename, "w") as f:
            f.write("Time (s),Temperature 1 (C),Temperature 2 (C)\n")

            for i in range(len(time)):
                f.write(f"{time[i]:.3f},{temp1[i]:.2f},{temp2[i]:.2f}\n")

        os.startfile(filename)


if __name__ == '__main__':
    app = QApplication()
    window = GraphWindow()
    window.show()
    app.exec()

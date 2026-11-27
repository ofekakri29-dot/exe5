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

        # matplotlib's toolbar is used only for its functions: zoom, reset and save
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
        pass

    def clear_button_method(self):
        pass

    def export_button_method(self):
        pass


if __name__ == '__main__':
    app = QApplication()
    window = GraphWindow()
    window.show()
    app.exec()

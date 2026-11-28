from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QSlider,
                               QDoubleSpinBox, QSpinBox, QComboBox, QCheckBox,
                               QVBoxLayout, QHBoxLayout)
from PySide6.QtCore import Qt, QTimer

from About import AboutWindow
from GraphWindow import GraphWindow
from Body import Body


class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.left_body = None
        self.right_body = None
        self.elapsed_time = 0
        self.experiment_number = 0
        self.materials = {
            "Aluminum": 900,
            "Copper": 385,
            "Iron": 450,
            "Water": 4186
        }
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)
        self.setupUI()
        self.left_temperature_changed()
        self.right_temperature_changed()
        self.update_equilibrium()

    def setupUI(self):
        self.setWindowTitle('Heat Transfer Simulation')
        self.setGeometry(100, 100, 900, 600)

        self.title_label = QLabel('Heat Transfer Between Two Bodies')
        self.title_label.setObjectName('title')
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # ----- left body -----
        self.left_name_label = QLabel('Body 1')
        self.left_name_label.setObjectName('body_name')
        self.left_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_body_box = QLabel()
        self.left_body_box.setObjectName('body_box')
        self.left_body_box.setMinimumSize(200, 140)
        self.left_body_box.setStyleSheet('background-color: rgb(200, 200, 200);')

        self.left_temperature_label = QLabel('Temperature:')
        self.left_temperature_value = QLabel('150.00 °C')
        self.left_temperature_value.setObjectName('temperature_value')

        self.left_temperature_slider = QSlider(Qt.Orientation.Horizontal)
        self.left_temperature_slider.setRange(0, 200)
        self.left_temperature_slider.setValue(150)
        self.left_temperature_slider.valueChanged.connect(self.left_temperature_changed)

        self.left_material_label = QLabel('Material:')
        self.left_material_combo = QComboBox()
        self.left_material_combo.addItem('Custom')
        self.left_material_combo.addItem('Aluminum')
        self.left_material_combo.addItem('Copper')
        self.left_material_combo.addItem('Iron')
        self.left_material_combo.addItem('Water')
        self.left_material_combo.currentTextChanged.connect(self.left_material_changed)

        self.left_mass_label = QLabel('Mass:')
        self.left_mass_input = QDoubleSpinBox()
        self.left_mass_input.setRange(0.01, 1000)
        self.left_mass_input.setDecimals(2)
        self.left_mass_input.setValue(2)
        self.left_mass_input.setSuffix(' kg')

        self.left_heat_capacity_label = QLabel('Heat capacity:')
        self.left_heat_capacity_input = QDoubleSpinBox()
        self.left_heat_capacity_input.setRange(1, 10000)
        self.left_heat_capacity_input.setDecimals(1)
        self.left_heat_capacity_input.setValue(900)
        self.left_heat_capacity_input.setSuffix(' J/kg°C')

        self.left_heater_label = QLabel('Heater power:')
        self.left_heater_input = QDoubleSpinBox()
        self.left_heater_input.setRange(0, 5000)
        self.left_heater_input.setDecimals(1)
        self.left_heater_input.setValue(0)
        self.left_heater_input.setSuffix(' W')

        left_layout = QVBoxLayout()
        left_layout.addWidget(self.left_name_label)
        left_layout.addWidget(self.left_body_box)
        left_layout.addLayout(self.make_row(self.left_temperature_label, self.left_temperature_value))
        left_layout.addWidget(self.left_temperature_slider)
        left_layout.addLayout(self.make_row(self.left_material_label, self.left_material_combo))
        left_layout.addLayout(self.make_row(self.left_mass_label, self.left_mass_input))
        left_layout.addLayout(self.make_row(self.left_heat_capacity_label, self.left_heat_capacity_input))
        left_layout.addLayout(self.make_row(self.left_heater_label, self.left_heater_input))
        left_layout.addStretch()

        # ----- right body -----
        self.right_name_label = QLabel('Body 2')
        self.right_name_label.setObjectName('body_name')
        self.right_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.right_body_box = QLabel()
        self.right_body_box.setObjectName('body_box')
        self.right_body_box.setMinimumSize(200, 140)
        self.right_body_box.setStyleSheet('background-color: rgb(200, 200, 200);')

        self.right_temperature_label = QLabel('Temperature:')
        self.right_temperature_value = QLabel('20.00 °C')
        self.right_temperature_value.setObjectName('temperature_value')

        self.right_temperature_slider = QSlider(Qt.Orientation.Horizontal)
        self.right_temperature_slider.setRange(0, 200)
        self.right_temperature_slider.setValue(20)
        self.right_temperature_slider.valueChanged.connect(self.right_temperature_changed)

        self.right_material_label = QLabel('Material:')
        self.right_material_combo = QComboBox()
        self.right_material_combo.addItem('Custom')
        self.right_material_combo.addItem('Aluminum')
        self.right_material_combo.addItem('Copper')
        self.right_material_combo.addItem('Iron')
        self.right_material_combo.addItem('Water')
        self.right_material_combo.currentTextChanged.connect(self.right_material_changed)

        self.right_mass_label = QLabel('Mass:')
        self.right_mass_input = QDoubleSpinBox()
        self.right_mass_input.setRange(0.01, 1000)
        self.right_mass_input.setDecimals(2)
        self.right_mass_input.setValue(1)
        self.right_mass_input.setSuffix(' kg')

        self.right_heat_capacity_label = QLabel('Heat capacity:')
        self.right_heat_capacity_input = QDoubleSpinBox()
        self.right_heat_capacity_input.setRange(1, 10000)
        self.right_heat_capacity_input.setDecimals(1)
        self.right_heat_capacity_input.setValue(385)
        self.right_heat_capacity_input.setSuffix(' J/kg°C')

        self.right_heater_label = QLabel('Heater power:')
        self.right_heater_input = QDoubleSpinBox()
        self.right_heater_input.setRange(0, 5000)
        self.right_heater_input.setDecimals(1)
        self.right_heater_input.setValue(0)
        self.right_heater_input.setSuffix(' W')

        right_layout = QVBoxLayout()
        right_layout.addWidget(self.right_name_label)
        right_layout.addWidget(self.right_body_box)
        right_layout.addLayout(self.make_row(self.right_temperature_label, self.right_temperature_value))
        right_layout.addWidget(self.right_temperature_slider)
        right_layout.addLayout(self.make_row(self.right_material_label, self.right_material_combo))
        right_layout.addLayout(self.make_row(self.right_mass_label, self.right_mass_input))
        right_layout.addLayout(self.make_row(self.right_heat_capacity_label, self.right_heat_capacity_input))
        right_layout.addLayout(self.make_row(self.right_heater_label, self.right_heater_input))
        right_layout.addStretch()

        # ----- simulation settings (middle) -----
        self.settings_label = QLabel('Simulation')
        self.settings_label.setObjectName('body_name')
        self.settings_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.heat_arrow_label = QLabel('')
        self.heat_arrow_label.setObjectName('heat_arrow')
        self.heat_arrow_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.heat_arrow_label.setMinimumHeight(50)

        self.conductance_label = QLabel('Conductance:')
        self.conductance_input = QDoubleSpinBox()
        self.conductance_input.setRange(0.01, 1000)
        self.conductance_input.setDecimals(2)
        self.conductance_input.setValue(10)
        self.conductance_input.setSuffix(' W/°C')

        self.time_step_label = QLabel('Time step:')
        self.time_step_input = QDoubleSpinBox()
        self.time_step_input.setRange(0.01, 60)
        self.time_step_input.setDecimals(2)
        self.time_step_input.setValue(1)
        self.time_step_input.setSuffix(' s')

        self.speed_label = QLabel('Update every:')
        self.speed_input = QSpinBox()
        self.speed_input.setRange(10, 1000)
        self.speed_input.setValue(50)
        self.speed_input.setSuffix(' ms')

        self.auto_stop_checkbox = QCheckBox('Stop automatically')
        self.auto_stop_checkbox.setChecked(False)

        self.auto_stop_label = QLabel('When difference below:')
        self.auto_stop_input = QDoubleSpinBox()
        self.auto_stop_input.setRange(0.01, 50)
        self.auto_stop_input.setDecimals(2)
        self.auto_stop_input.setValue(0.1)
        self.auto_stop_input.setSuffix(' °C')

        self.elapsed_time_label = QLabel('Elapsed time:')
        self.elapsed_time_value = QLabel('0.0 s')
        self.elapsed_time_value.setObjectName('temperature_value')

        self.equilibrium_label = QLabel('Expected equilibrium:')
        self.equilibrium_value = QLabel('')
        self.equilibrium_value.setObjectName('temperature_value')

        self.heat_flow_label = QLabel('Heat flow:')
        self.heat_flow_value = QLabel('0.0 W')
        self.heat_flow_value.setObjectName('temperature_value')

        middle_layout = QVBoxLayout()
        middle_layout.addWidget(self.settings_label)
        middle_layout.addWidget(self.heat_arrow_label)
        middle_layout.addLayout(self.make_row(self.conductance_label, self.conductance_input))
        middle_layout.addLayout(self.make_row(self.time_step_label, self.time_step_input))
        middle_layout.addLayout(self.make_row(self.speed_label, self.speed_input))
        middle_layout.addWidget(self.auto_stop_checkbox)
        middle_layout.addLayout(self.make_row(self.auto_stop_label, self.auto_stop_input))
        middle_layout.addLayout(self.make_row(self.elapsed_time_label, self.elapsed_time_value))
        middle_layout.addLayout(self.make_row(self.equilibrium_label, self.equilibrium_value))
        middle_layout.addLayout(self.make_row(self.heat_flow_label, self.heat_flow_value))
        middle_layout.addStretch()

        bodies_layout = QHBoxLayout()
        bodies_layout.addLayout(left_layout)
        bodies_layout.addLayout(middle_layout)
        bodies_layout.addLayout(right_layout)

        # ----- buttons -----
        self.start_stop_button = QPushButton('Start')
        self.start_stop_button.setObjectName('start_stop_button')
        self.start_stop_button.setCheckable(True)
        self.start_stop_button.clicked.connect(self.start_stop_button_method)

        self.reset_button = QPushButton('Reset')
        self.reset_button.clicked.connect(self.reset_button_method)

        self.graph_button = QPushButton('Graphs')
        self.graph_button.clicked.connect(self.open_graph_window)

        self.about_button = QPushButton('About')
        self.about_button.setObjectName('about_button')
        self.about_button.clicked.connect(self.open_about_window)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.start_stop_button)
        buttons_layout.addWidget(self.reset_button)
        buttons_layout.addWidget(self.graph_button)
        buttons_layout.addWidget(self.about_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addLayout(bodies_layout)
        main_layout.addStretch()
        main_layout.addLayout(buttons_layout)
        self.setLayout(main_layout)

        self.left_material_combo.setCurrentText('Aluminum')
        self.right_material_combo.setCurrentText('Copper')

        self.left_temperature_slider.valueChanged.connect(self.update_equilibrium)
        self.right_temperature_slider.valueChanged.connect(self.update_equilibrium)
        self.left_mass_input.valueChanged.connect(self.update_equilibrium)
        self.right_mass_input.valueChanged.connect(self.update_equilibrium)
        self.left_heat_capacity_input.valueChanged.connect(self.update_equilibrium)
        self.right_heat_capacity_input.valueChanged.connect(self.update_equilibrium)
        self.left_heater_input.valueChanged.connect(self.update_equilibrium)
        self.right_heater_input.valueChanged.connect(self.update_equilibrium)
        self.speed_input.valueChanged.connect(self.speed_changed)

    def make_row(self, label, widget):
        row = QHBoxLayout()
        row.addWidget(label)
        row.addWidget(widget)
        return row

    def speed_changed(self):
        if self.timer.isActive():
            self.timer.setInterval(self.speed_input.value())

    def update_equilibrium(self):
        if self.timer.isActive():
            return

        P1 = self.left_heater_input.value()
        P2 = self.right_heater_input.value()

        if P1 > 0 or P2 > 0:
            self.equilibrium_value.setText("No equilibrium")
            return

        m1 = self.left_mass_input.value()
        m2 = self.right_mass_input.value()

        c1 = self.left_heat_capacity_input.value()
        c2 = self.right_heat_capacity_input.value()

        T1 = self.left_temperature_slider.value()
        T2 = self.right_temperature_slider.value()

        T_eq = (m1 * c1 * T1 + m2 * c2 * T2) / (m1 * c1 + m2 * c2)

        self.equilibrium_value.setText(f"{T_eq:.2f} °C")

    def left_temperature_changed(self):
        temperature = self.left_temperature_slider.value()
        self.left_temperature_value.setText(f"{temperature:.2f} °C")
        red = int(255 * temperature / 200)
        blue = 255 - red
        self.left_body_box.setStyleSheet(f"background-color: rgb({red}, 0, {blue});")

    def right_temperature_changed(self):
        temperature = self.right_temperature_slider.value()
        self.right_temperature_value.setText(f"{temperature:.2f} °C")
        red = int(255 * temperature / 200)
        blue = 255 - red
        self.right_body_box.setStyleSheet(f"background-color: rgb({red}, 0, {blue});")

    def set_inputs_enabled(self, enabled):
        self.left_temperature_slider.setEnabled(enabled)
        self.right_temperature_slider.setEnabled(enabled)

        self.left_material_combo.setEnabled(enabled)
        self.right_material_combo.setEnabled(enabled)

        self.left_mass_input.setEnabled(enabled)
        self.right_mass_input.setEnabled(enabled)

        self.left_heat_capacity_input.setEnabled(enabled)
        self.right_heat_capacity_input.setEnabled(enabled)

        if enabled:
            self.left_material_changed()
            self.right_material_changed()

    def left_material_changed(self):
        material = self.left_material_combo.currentText()

        if material == "Custom":
            self.left_heat_capacity_input.setEnabled(True)

        else:
            self.left_heat_capacity_input.setValue(self.materials[material])
            self.left_heat_capacity_input.setEnabled(False)

    def right_material_changed(self):
        material = self.right_material_combo.currentText()

        if material == "Custom":
            self.right_heat_capacity_input.setEnabled(True)

        else:
            self.right_heat_capacity_input.setValue(self.materials[material])
            self.right_heat_capacity_input.setEnabled(False)

    def start_stop_button_method(self):
        if self.start_stop_button.isChecked():

            self.left_body = Body(
                self.left_mass_input.value(),
                self.left_heat_capacity_input.value(),
                self.left_temperature_slider.value()
            )

            self.right_body = Body(
                self.right_mass_input.value(),
                self.right_heat_capacity_input.value(),
                self.right_temperature_slider.value()
            )

            self.set_inputs_enabled(False)

            self.elapsed_time = 0
            self.experiment_number += 1
            self.elapsed_time_value.setText("0.0 s")
            self.heat_flow_value.setText("0.0 W")
            self.heat_arrow_label.setText("")

            self.time_history = []
            self.body1_temp_history = []
            self.body2_temp_history = []

            self.time_history.append(0)
            self.body1_temp_history.append(self.left_body.temperature)
            self.body2_temp_history.append(self.right_body.temperature)

            self.start_stop_button.setText("Stop")
            self.timer.start(self.speed_input.value())

        else:
            self.timer.stop()
            self.start_stop_button.setText("Start")
            self.set_inputs_enabled(True)

    def timer_method(self):
        sigma = self.conductance_input.value()
        dt = self.time_step_input.value()

        P1 = self.left_heater_input.value()
        P2 = self.right_heater_input.value()

        T1 = self.left_body.temperature
        T2 = self.right_body.temperature

        I1 = sigma * (T2 - T1)
        I2 = sigma * (T1 - T2)

        self.heat_flow_value.setText(f"{abs(I1):.1f} W")

        if I1 < 0:
            self.heat_arrow_label.setText("→")
        elif I1 > 0:
            self.heat_arrow_label.setText("←")
        else:
            self.heat_arrow_label.setText("")

        Q1 = I1 * dt + P1 * dt
        Q2 = I2 * dt + P2 * dt

        new_T1 = self.left_body.add_heat(Q1)
        new_T2 = self.right_body.add_heat(Q2)

        if new_T1 > 200:
            new_T1 = 200
            self.left_body.temperature = 200

        if new_T1 < 0:
            new_T1 = 0
            self.left_body.temperature = 0

        if new_T2 > 200:
            new_T2 = 200
            self.right_body.temperature = 200

        if new_T2 < 0:
            new_T2 = 0
            self.right_body.temperature = 0

        self.elapsed_time += dt
        self.elapsed_time_value.setText(f"{self.elapsed_time:.1f} s")

        self.time_history.append(self.elapsed_time)
        self.body1_temp_history.append(new_T1)
        self.body2_temp_history.append(new_T2)

        self.left_temperature_slider.setValue(round(new_T1))
        self.right_temperature_slider.setValue(round(new_T2))

        self.left_temperature_value.setText(f"{new_T1:.2f} °C")
        self.right_temperature_value.setText(f"{new_T2:.2f} °C")

        difference = abs(new_T1 - new_T2)

        if self.auto_stop_checkbox.isChecked() and difference < self.auto_stop_input.value() and P1 == 0 and P2 == 0:
            self.timer.stop()
            self.start_stop_button.setChecked(False)
            self.start_stop_button.setText("Start")
            self.set_inputs_enabled(True)
            self.elapsed_time_value.setText(f"Equilibrium reached: {self.elapsed_time:.1f} s")

    def reset_button_method(self):
        self.timer.stop()
        self.start_stop_button.setChecked(False)
        self.start_stop_button.setText("Start")
        self.set_inputs_enabled(True)

        self.left_material_combo.setCurrentText("Aluminum")
        self.right_material_combo.setCurrentText("Copper")

        self.left_mass_input.setValue(2)
        self.right_mass_input.setValue(1)

        self.left_heat_capacity_input.setValue(900)
        self.right_heat_capacity_input.setValue(385)

        self.left_heater_input.setValue(0)
        self.right_heater_input.setValue(0)

        self.conductance_input.setValue(10)
        self.time_step_input.setValue(1)
        self.speed_input.setValue(50)

        self.auto_stop_checkbox.setChecked(False)
        self.auto_stop_input.setValue(0.1)

        self.left_temperature_slider.setValue(150)
        self.right_temperature_slider.setValue(20)

        self.left_temperature_changed()
        self.right_temperature_changed()

        self.elapsed_time = 0
        self.elapsed_time_value.setText("0.0 s")
        self.heat_flow_value.setText("0.0 W")
        self.heat_arrow_label.setText("")

        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        self.experiment_number = 0

        self.left_body = None
        self.right_body = None

        self.graph_window.clear_button_method()

    def open_graph_window(self):
        self.graph_window.show()

    def open_about_window(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.graph_window.close()
        self.about_window.close()


if __name__ == '__main__':
    app = QApplication()

    with open('style.qss') as f:
        app.setStyleSheet(f.read())

    window = HeatTransfer()
    window.show()
    app.exec()

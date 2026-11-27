from PySide6.QtWidgets import QApplication, QWidget

class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setGeometry(100,100,650,400)

if __name__ == "__main__":
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()

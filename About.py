from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtGui import QPixmap


class AboutWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('About - Heat Transfer Simulation')
        self.setGeometry(1020, 100, 380, 640)
        self.setStyleSheet('background-color: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, '
                           'stop: 0 #1e2a38, stop: 1 #0b1220); color: white;')

        self.title = QLabel('About Me', self)
        self.title.setGeometry(30, 20, 320, 40)
        self.title.setStyleSheet('background: transparent; font-size: 28px; font-weight: bold; color: #f5c518;')

        self.subtitle = QLabel('Heat Transfer Simulation - Exercise 5', self)
        self.subtitle.setGeometry(30, 62, 320, 24)
        self.subtitle.setStyleSheet('background: transparent; font-size: 14px; color: #cbd5e1;')

        self.picture = QLabel(self)
        self.picture.setGeometry(40, 100, 300, 300)
        self.picture.setStyleSheet('border: 3px solid #f5c518; border-radius: 12px;')
        image = QPixmap('about_image.png').scaled(300, 300)
        self.picture.setPixmap(image)

        self.name = QLabel('Ofek Akri', self)
        self.name.setGeometry(30, 420, 320, 32)
        self.name.setStyleSheet('background: transparent; font-size: 22px; font-weight: bold;')

        self.role = QLabel('Mechanical Engineering Student, Afeka', self)
        self.role.setGeometry(30, 455, 320, 24)
        self.role.setStyleSheet('background: transparent; font-size: 14px; color: #cbd5e1;')

        self.email = QLabel('ofekakri29@gmail.com', self)
        self.email.setGeometry(30, 495, 320, 26)
        self.email.setStyleSheet('background: transparent; font-size: 15px;')

        self.linkedin = QLabel('<a href="https://www.linkedin.com/in/ofek-akri" style="color: #4da3ff;">My LinkedIn page</a>', self)
        self.linkedin.setGeometry(30, 530, 320, 26)
        self.linkedin.setStyleSheet('background: transparent; font-size: 15px;')
        self.linkedin.setOpenExternalLinks(True)

        self.github = QLabel('<a href="https://github.com/ofekakri29-dot/exe5" style="color: #4da3ff;">Project code on GitHub</a>', self)
        self.github.setGeometry(30, 565, 320, 26)
        self.github.setStyleSheet('background: transparent; font-size: 15px;')
        self.github.setOpenExternalLinks(True)


if __name__ == '__main__':
    app = QApplication()
    window = AboutWindow()
    window.show()
    app.exec()

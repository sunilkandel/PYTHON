#Digital Clock using Python (PyQt5)

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.initUI()
        
    def initUI(self): 
        self.setWindowTitle("Python Digital Clock")
        self.setGeometry(600, 200, 900, 300)
        
        
        Vbox = QVBoxLayout()
        Vbox.addWidget(self.time_label)
        self.setLayout(Vbox)
        
        self.time_label.setAlignment(Qt.AlignCenter)
        
        
        self.time_label.setStyleSheet("font-size: 150px;"
                                      "font-family: cursive;"
                                      "font-weight: 1000;"
                                      "color: white;")
                                       #"background: #838383;"
        
        self.setStyleSheet("background-color: #000D27;")
        
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        
        
        
        
    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())
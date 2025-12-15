#Python stopwatch program
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton
from PyQt5.QtCore import QTimer, QTime, Qt



class Stopwatch(QWidget):
    def __init__(self):
       super().__init__()
       self.time = QTime(0,0,0,0)
       self.Time_label =  QLabel("00 : 00 : 00 .00")
       self.Start_button = QPushButton("Start", self)
       self.Stop_button = QPushButton("Stop", self)
       self.Reset_button = QPushButton("Reset", self)
       self.Timer = QTimer(self)
       self.initUI()


    def initUI(self):
        self.setWindowTitle("Python Stop Watch")
        self.setGeometry(600, 200, 650, 250)
       
       
        Vbox = QVBoxLayout (self)
        Vbox.addWidget(self.Time_label)

        self.setLayout(Vbox)
        self.Time_label.setAlignment(Qt.AlignCenter)
        
        Hbox = QHBoxLayout(self)
        
        Hbox.addWidget(self.Start_button)
        Hbox.addWidget(self.Stop_button)
        Hbox.addWidget(self.Reset_button)

        Vbox.addLayout(Hbox)

        
        self.setStyleSheet("""
                           
                            QLabel, QPushButton{
                            font-family: cursive;
                            font-weight: bold;
                            padding: 20px;  
                        }
                        
                        QPushButton {
                            font-size: 50px;
                            background-color: #c5f1ff;
                            border-radius: 14px;
                            border: 2px solid #007295;
                        }
                        
                        QLabel{
                            font-size: 120px;
                            background-color: #53b3d1;
                            
                            border-radius: 20px
                        }
                           )                   
        """)
        self.Start_button.clicked.connect(self.Start)
        self.Stop_button.clicked.connect(self.Stop)
        self.Reset_button.clicked.connect(self.Reset)

        self.Timer.timeout.connect(self.Update_display)


    def Start(self):   
        self.Timer.start(10)
    
    def Stop(self):   
        self.Timer.stop()
    
    def Reset(self):   
        self.Timer.stop()
        self.time = QTime(0,0,0,0)
        self.Time_label.setText(self.Format_time(self.time))
    
    def Format_time(self, time):   
        Hour = time.hour()
        Min = time.minute()
        Sec = time.second()
        Millisecond = time.msec()  // 10
        
        return f"{Hour:02} : {Min:02} : {Sec:02} .{Millisecond:02}"
    
    def Update_display(self):
        self.time = self.time.addMSecs(10)
        self.Time_label.setText(self.Format_time(self.time))
       
       
if __name__ == "__main__":
    app = QApplication(sys.argv) 
    Stopwatch = Stopwatch()
    Stopwatch.show()
    sys.exit(app.exec_())
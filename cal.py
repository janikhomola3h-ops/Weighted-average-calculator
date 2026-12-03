from PySide6.QtWidgets import QApplication, QWidget, QMainWindow
from PySide6.QtGui import QIcon
import os
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        #Setting up an title for window
        self.setWindowTitle("Weighted calculator")

        #Setting up an icon for window
        basedir = os.path.dirname(os.path.abspath(__file__)) #getting ABS icon path
        i_path = os.path.join(basedir, "calc.png")
        self.setWindowIcon(QIcon(i_path)) #showing icon of the app

def main():
    #Creating app
    app = QApplication(sys.argv)

    #Creating window + showing the window
    window = MainWindow()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()
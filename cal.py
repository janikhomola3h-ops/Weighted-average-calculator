from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QVBoxLayout, QComboBox, QPushButton, QStackedWidget, QLabel
from PySide6.QtGui import QIcon
import os
import sys
import sqlite3

class Database():
    def __init__(self):
        self.conn = sqlite3.connect("grade_db.db")
        self.cur = self.conn.cursor()
        self.cur.execute("""
CREATE TABLE IF NOT EXISTS grade_db(subect TEXT, mark REAL, value FLOAT)""")
        self.conn.commit()

    def save_new_mark(self, subj, mark, value): #Function for adding mark in to the DB
        self.cur.execute("INSERT INTO grade_db (subject, markm value) VALUES (?, ?, ?)", (subj, mark, value))
        self.conn.commit()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        #Setting up an title for window
        self.setWindowTitle("Weighted calculator")

        #Setting up an icon for window
        basedir = os.path.dirname(os.path.abspath(__file__)) #getting ABS icon path
        i_path = os.path.join(basedir, "calc.png")
        self.setWindowIcon(QIcon(i_path)) #showing icon of the app

        #Dropdown box adding + settings
        self.dropdown_box = QComboBox()
        self.dropdown_box.addItems(["ČJ","JA","JN","ZSV","D","Z","M","F","CH","B","TV","Seminář z Matematiky"])

        #Add new permanent mark button
        self.to_db_save = QPushButton("Save new mark to DB")



        #Setting up a layout + adding components to it
        self.central_widget = QWidget()
        layout = QVBoxLayout(self.central_widget)
        layout.addWidget(self.dropdown_box)
        self.setCentralWidget(self.central_widget)
        layout.addWidget(self.to_db_save)

        #Creating stack of pages + adding pages in to it
        self.stack = QStackedWidget()
        self.stack.addWidget(MainWindow)
        self.stack.addWidget(AddMarkToDB)

class AddMarkToDB():
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        text = QLabel("TEST")

        layout.addWidget(text)
        
def main():
    #Creating app
    app = QApplication(sys.argv)

    #Creating window + showing the window
    window = MainWindow()
    db = Database()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()
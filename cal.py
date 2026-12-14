from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QVBoxLayout, QComboBox, QPushButton, QStackedWidget, QLabel, QSpinBox, QDoubleSpinBox
from PySide6.QtGui import QIcon
import os
import sys
import sqlite3

class Database():
    def __init__(self):
        self.conn = sqlite3.connect("grade_db.db")
        self.cur = self.conn.cursor()
        self.cur.execute("""
CREATE TABLE IF NOT EXISTS grade_db(subject TEXT, mark REAL, value FLOAT)""")
        self.conn.commit()

    def save_new_mark(self, sub, mark, value): #Function for adding mark in to the DB
        self.cur.execute("INSERT INTO grade_db (subject, mark, value) VALUES (?, ?, ?)", (sub, mark, value))
        self.conn.commit()

class MainWindow(QMainWindow):
    def __init__(self, db):
        super().__init__()

        #def database 
        self.db = db

        #Setting up an title for window
        self.setWindowTitle("Weighted calculator")

        #Setting up an icon for window
        basedir = os.path.dirname(os.path.abspath(__file__)) #getting ABS icon path
        i_path = os.path.join(basedir, "calc.png")
        self.setWindowIcon(QIcon(i_path)) #showing icon of the app

        #Def each pages 
        self.main_page = MainPage()
        self.add_mark_to_DB = AddMarkToDB()

        #Creating stack of pages + adding pages in to it
        self.stack = QStackedWidget()
        self.stack.addWidget(self.main_page) # 0
        self.stack.addWidget(self.add_mark_to_DB)# 1

        #Setting up a layout as central widget
        self.central_widget = self.setCentralWidget(self.stack)

        #Connecting buttons at all pages
        self.main_page.to_db_save_button.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        self.add_mark_to_DB.back_button_ADDMARK.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.add_mark_to_DB.save_button.clicked.connect(self.save_mark)

    def save_mark(self): #Creating variables for saving them in DB
        sub, mark, weight = self.add_mark_to_DB.get_data_from_user()
        self.db.save_new_mark(sub, mark, weight)
        

class MainPage(QWidget):
    def __init__(self):
        super().__init__()
        #Dropdown box adding + settings
        self.dropdown_box = QComboBox()
        self.dropdown_box.addItems(["ČJ","JA","JN","ZSV","D","Z","M","F","CH","B","TV","Seminář z Matematiky"])

        #Add new permanent mark button + connecting the button
        self.to_db_save_button = QPushButton("Save new mark to DB")

        #Setting up layout + adding widget et cetera
        layout = QVBoxLayout(self)
        layout.addWidget(self.dropdown_box)
        layout.addWidget(self.to_db_save_button)


class AddMarkToDB(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        #Adding dropdown box for selecting the subject 
        self.dropdown_box_select_subect = QComboBox()
        self.dropdown_box_select_subect.addItems(["ČJ","JA","JN","ZSV","D","Z","M","F","CH","B","TV","Seminář z Matematiky"])

        #pole for entering mark + settings
        self.mark_pole = QSpinBox()
        self.mark_pole.setRange(1, 5)
        self.mark_pole.setValue(1)

        #pole for entering weight of the mark + settings 
        self.weight_pole = QDoubleSpinBox()
        self.weight_pole.setRange(0.1, 1.0)
        self.weight_pole.setValue(1.0)
        self.weight_pole.setSingleStep(0.1)

        #Back button for getting back on MainPage
        self.back_button_ADDMARK = QPushButton("Back")

        #Save buttor for storing mark to DB
        self.save_button = QPushButton("Save")

        #Adding widgets to layout
        layout.addWidget(self.dropdown_box_select_subect)
        layout.addWidget(self.mark_pole)
        layout.addWidget(self.weight_pole)
        layout.addWidget(self.save_button)
        layout.addWidget(self.back_button_ADDMARK)

    def get_data_from_user(self):
        self.output_subj = self.dropdown_box_select_subect.currentText()
        self.output_mark = self.mark_pole.value()
        self.output_weight = self.weight_pole.value()

        #returning values
        return self.output_subj, self.output_mark, self.output_weight



        
        
def main():
    #Creating app
    app = QApplication(sys.argv)

    #Creating window + showing the window
    db = Database()
    window = MainWindow(db)
    window.show()
    app.exec()

if __name__ == "__main__":
    main()
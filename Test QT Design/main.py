import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from test_ui import Ui_MainWindow

class MyApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        #Connect the button click event to a function
        self.pushButton.clicked.connect(self.on_button_click)
    
    def on_button_click(self):
        #Get the text from the text edits
        text1 = self.textEdit.toPlainText()
        text2 = self.textEdit_2.toPlainText()
        text3 = self.textEdit_3.toPlainText()

        #Print the texts to the console
        print("Text 1:", text1)
        print("Text 2:", text2)
        print("Text 3:", text3)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
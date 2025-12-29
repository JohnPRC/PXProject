from PyQt5.QtWidgets import QApplication,QMainWindow,QPushButton,QComboBox,QLabel,QMessageBox
from PyQt5.QtWidgets import QTableWidget,QTextBrowser,QPlainTextEdit,QFrame,QTableWidgetItem
from main_interface import Ui_MainWindow
import sys

class SendingAPI(QMainWindow,Ui_MainWindow):
    def __init__(self):
        super().__init__()
        # 调用方法，生成界面
        self.setupUi(self)


        # 编写QTabelWidgets的功能代码
        self.tableWidget.setColumnCount(3)  # 三列：编号、名称、值
        self.tableWidget.setHorizontalHeaderLabels(["编号", "名称", "值"])
        self.pushButton_2.clicked.connect(self.Plus)
        self.pushButton_3.clicked.connect(self.Minus)
        self.pushButton_5.clicked.connect(self.Enter_Info)

    #tableWidgets内容的加减
    def Plus(self):
        current_row_num = self.tableWidget.rowCount()  
        self.tableWidget.insertRow(current_row_num)    
        self.tableWidget.setItem(current_row_num, 0, QTableWidgetItem(str(current_row_num + 1)))
        self.tableWidget.setItem(current_row_num, 1, QTableWidgetItem(""))
        self.tableWidget.setItem(current_row_num, 2, QTableWidgetItem(""))


    def Minus(self):
        current_row_num = self.tableWidget.rowCount()
        if current_row_num == 0:
            return  
        selected_row = self.tableWidget.currentRow()
        target_row = selected_row if selected_row != -1 else (current_row_num - 1)
        self.tableWidget.removeRow(target_row)  
        self.update_table_numbers() 


    def update_table_numbers(self):
        total_rows = self.tableWidget.rowCount()
        for i in range(total_rows):
            self.tableWidget.setItem(i, 0, QTableWidgetItem(str(i + 1)))


    def Enter_Info(self):
        info = self.content_got()
        if info == None:
            self.show_warnbox()
            return
        for i in info:
            if i is None:
                self.show_warnbox()
                return
        info_input = f"-----{str(info[1])}-----" + "\n" + f"-----{str(info[2])}-----"
        self.plainTextEdit.appendPlainText(info_input)


    def show_warnbox(self):
        QMessageBox.warning(self,"警告","输入不完全，请重新输入！")


    def content_got(self):
        content = []
        selected_row = self.tableWidget.currentRow()
        if selected_row == -1:
            return
        total_column = self.tableWidget.columnCount()
        for column in range(total_column):
            cell_item = self.tableWidget.item(selected_row,column)
            if cell_item is not None:
                cell_text = cell_item.text()
            else:
                cell_text = ""
            content.append(cell_text)
        return content


app = QApplication(sys.argv)
window_1 = SendingAPI()
window_1.show()
sys.exit(app.exec_())

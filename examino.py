from PyQt6.QtWidgets import QApplication, QWidget, QMainWindow, QVBoxLayout, QLabel, QPushButton, QSizePolicy, QDialog, QFileDialog
from PyQt6.QtCore import QSize, Qt
import sys
import os

class FileManagementWindow(QDialog):
    def __init__(self, parent = None):
        super().__init__()
        self.setWindowTitle("Manage Files")
        self.resize(350,200)

        self.addfbtn = QPushButton("Add File")
        self.addfbtn.clicked.connect(self.select_file)

        self.label = QLabel("Added Files: ")
        self.path_label = QLabel("No file selected.")
        self.path_label.setWordWrap(True)

        layout = QVBoxLayout()

        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.accept)  # Closes the dialog
        layout.addWidget(close_btn)

        layout.addWidget(self.path_label)
        layout.addWidget(self.addfbtn)
        layout.addWidget(self.label)
        layout.addSpacing(15)
        self.setLayout(layout)

    def select_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select a File", "", "All Files (*)"
        )
        if file_path:
            self.selected_file_path = file_path
            file_name = os.path.basename(file_path)

            self.path_label.setText(f"Name: {file_name}")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(150,150,400,250)
        self.setWindowTitle("Examinose")

        container = QWidget()
        VertLayout = QVBoxLayout()

        self.title = QLabel("Welcome to Examinose")

        self.title.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        self.title.setStyleSheet("""
            QLabel{
                background-color: green;
                color: white;
                font-size: 20px;
                border-radius: 5px;
                padding: 8px 16px;
            }""")

        self.btn1 = QPushButton("Manage Files")
        self.btn1.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        self.btn1.setStyleSheet("""
        QPushButton {
            background-color: #2198db;
            color: white;
            font-size: 16px;
            border-radius: 5px;
            padding: 8px 16px;
        }
        QPushButton:hover {
            background-color: red;
        }""")
        self.btn1.clicked.connect(self.ManageFiles)

        self.btn2 = QPushButton("Manage Rooms")
        self.btn2.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        self.btn2.setStyleSheet("""
                QPushButton {
                    background-color: #2198db;
                    color: white;
                    font-size: 16px;
                    border-radius: 5px;
                    padding: 8px 16px;
                }
                QPushButton:hover {
                    background-color: red;
                }""")

        self.btn3 = QPushButton("Print")
        self.btn3.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        self.btn3.setStyleSheet("""
                QPushButton {
                    background-color: #2198db;
                    color: white;
                    font-size: 16px;
                    border-radius: 5px;
                    padding: 8px 16px;
                }
                QPushButton:hover {
                    background-color: red;
                }""")
        

        VertLayout.addWidget(self.title)
        VertLayout.addWidget(self.btn1,alignment=Qt.AlignmentFlag.AlignHCenter)
        VertLayout.addWidget(self.btn2,alignment=Qt.AlignmentFlag.AlignHCenter)
        VertLayout.addWidget(self.btn3,alignment=Qt.AlignmentFlag.AlignHCenter)
        
        VertLayout.setSpacing(15)
        VertLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        

        container.setLayout(VertLayout)
        self.setCentralWidget(container)

    def ManageFiles(self):
        dialog = FileManagementWindow(self)
        dialog.exec()

app  = QApplication(sys.argv)

window = MainWindow()

window.show()

app.exec()
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QFrame


from PySide6.Qt3DCore import *
from PySide6.Qt3DRender import *
from PySide6.Qt3DInput import *
from PySide6.Qt3DExtras import *
from PySide6.Qt3DLogic import *
from PySide6.Qt3DAnimation import *

print("Module:", Qt3DCore)
print("Has Qt3DCore.QEntity?", hasattr(Qt3DCore, "QEntity"))
print("Some names:", [n for n in dir(Qt3DCore) if n.startswith("Q")][:30])



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RoboModel")

        central = QWidget(self)
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        layout.addWidget(QLabel("Hello Robot!"))

        self.button = QPushButton("Click Me")
        layout.addWidget(self.button)
        self.button.clicked.connect(self.button_clicked)  # wire it

        # optional: a visible frame/panel

        self.view = Qt3DExtras.Qt3DWindow()
        container = QWidget.createWindowContainer(self.view)
        layout.addWidget(container)


    def button_clicked(self):
        print("Button clicked!")

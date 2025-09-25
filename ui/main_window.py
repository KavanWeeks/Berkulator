from ui.Viewport import Viewport

from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QFrame, QHBoxLayout
from PySide6.QtGui import QColor, QPalette

from PySide6.Qt3DCore import *
from PySide6.Qt3DRender import *
from PySide6.Qt3DInput import *
from PySide6.Qt3DExtras import *
from PySide6.Qt3DLogic import *
from PySide6.Qt3DAnimation import *

print("Module:", Qt3DCore)
print("Has Qt3DCore.QEntity?", hasattr(Qt3DCore, "QEntity"))
print("Some names:", [n for n in dir(Qt3DCore) if n.startswith("Q")][:30])

class Color(QWidget):
    def __init__(self, color):
        super().__init__()
        self.setAutoFillBackground(True)

        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(color))
        self.setPalette(palette)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Berkulator")        #setting the window title

        central = QWidget(self)                 #Setting the screen 
        self.setCentralWidget(central)

        LayoutV = QVBoxLayout(central)          #Setting the vertical layout

        self.button = QPushButton("Click Me")   #Adding a button to the top
        LayoutV.addWidget(self.button)

        LayoutH1 = QHBoxLayout()
        LayoutH2 = QHBoxLayout()
        LayoutV.addLayout(LayoutH1, 3)
        LayoutV.addLayout(LayoutH2, 1)

        self.button.clicked.connect(self.button_clicked)  # wire the button to a script below

        self.viewport = Viewport()  # Keep a reference to prevent garbage collection
        LayoutH1.addWidget(self.viewport.container, 3)
        LayoutH1.addWidget(Color('red'), 1)
        LayoutH2.addWidget(Color('blue'), 3)
        LayoutH2.addWidget(Color('green'), 1)


    def button_clicked(self):
        print("Button clicked!")

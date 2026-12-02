import requests
import sys

from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import Qt

#creates the application
app = QApplication(sys.argv)

#create main window
window = QWidget()
window.setWindowTitle("Weather Dashboard")
window.resize(400, 600)
window.setMaximumSize(320, 480)













api_key = "b9ad82f380064653e50a1e7040366bb4"
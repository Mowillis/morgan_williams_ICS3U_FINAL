import PyQt6
import requests
import sys
from PyQt6.QtWidgets import (QApplication, QHBoxLayout, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, )
from PyQt6.QtCore import (Qt)

api_key = "b9ad82f380064653e50a1e7040366bb4"

base_url = "https://api.openweathermap.org/data/4.0/weather"

#main program
class InputWindow(QWidget):

  def __init__(self):
    super().__init__()

    #main window size
    self.setWindowTitle("Weather App")
    self.resize(650, 450)

    #Search bar
    self.city_input = QLineEdit()
    self.city_input.setPlaceholderText("Enter a city...")
    self.city_input.setFixedHeight(40)

    #Search Button
    search_button = QPushButton("Search")
    search_button.setFixedHeight(40)
    search_button.setFixedWidth(100)

    #Trigger submission when the user presses Enter
    self.city_input.returnPressed.connect(self.process_input)

    self.result_label = QLabel("Output will appear here.")

    #Temperature
    self.temperature = QLabel("--°C")
    self.temperature.setAlignment(Qt.AlignmentFlag.AlignCenter)
    self.temperature.setStyleSheet("font-size; 55px; font-weight: bold;")

    #Weather description
    self.description = QLabel("Search for a city")
    self.description.setAlignment(Qt.AlignmentFlag.AlignCenter)
    self.description.setStyleSheet("font-size; 20px;")

    #window apperance
    self.setStyleSheet("""
      Qwidget {
        background-color: #14243D;
        color: white;
        font-family: 15px;
}
      QLineEdit {
        background-color: #263B59;
        color: white;
        border: 1px solid #526985;
        border-radius: 8px;
        padding: 10px;
        font-size 15px;
}
      QPushButton {
        background-color: #3986FD
        color: white;
        border: none;
        border-radius: 8px;
        font-size: 15px;
        font-weight: bold;
}
      QPushButton:hover{
        background-color: #559CF0
}
""")
    
    #Arrange widgets in a layout
    layout = QVBoxLayout()

    #App Title
    title = QLabel("WEATHER APP")
    title.setAlignment(Qt.AlignmentFlag.AlignCenter)
    title.setStyleSheet("font-size: 28px; font-weight: bold;")

    #Search Layout
    search_layout = QHBoxLayout()
    search_layout.addWidget(self.city_input)
    search_layout.addWidget(search_button)

    #Arrange Everything
    layout.addWidget(title)
    layout.addSpacing(20)
    layout.addLayout(search_layout)
    layout.addSpacing(35)
    layout.addWidget(self.temperature)
    layout.addWidget(self.description)
    layout.addSpacing(20)
    layout.addWidget(self.result_label)

    layout.setContentsMargins(35, 30, 35, 30)
    layout.setSpacing(15)
    self.setLayout(layout)

  def process_input(self):
    #Retrieve text using .text()
    user_text = self.city_input.text()
    self.result_label.setText(f"You typed: {user_text}")


if __name__ == "__main__":
  app = QApplication(sys.argv)

  window = InputWindow()
  window.show()

  sys.exit(app.exec())

import PyQt6
import requests
import sys
from PyQt6.QtWidgets import (QApplication, QHBoxLayout, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel,)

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
    self.temperature.setStyleSheet("font-size; 45px")

    #Weather description
    self.description = QLabel("Search for a city")

    #Search layout
    search_layout = QHBoxLayout()

    search_layout.addWidget(self.city_input)
    search_layout.addWidget(search_button)

    #Arrange widgets in a layout
    layout = QVBoxLayout()

    layout.addLayout(search_layout)
    layout.addWidget(self.temperature)
    layout.addWidget(self.description)
    layout.addWidget(self.result_label)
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

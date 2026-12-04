import PyQt6
import requests
import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel,)

api_key = "b9ad82f380064653e50a1e7040366bb4"

base_url = "https://api.openweathermap.org/data/4.0/weather"

#main program
class InputWindow(QWidget):

  def __init__(self):
    super().__init__()
    self.setWindowTitle("PyQt6 Input Box")
    self.resize(300, 150)

    #Create the input box
    self.input_box = QLineEdit()
    self.input_box.setPlaceholderText("Type something here...")

    #Trigger submission when the user presses Enter
    self.input_box.returnPressed.connect(self.process_input)

    #Create a button and label to interact with the input
    self.submit_btn = QPushButton("Submit")
    self.submit_btn.clicked.connect(self.process_input)

    self.result_label = QLabel("Output will appear here.")

    #Arrange widgets in a layout
    layout = QVBoxLayout()
    layout.addWidget(self.input_box)
    layout.addWidget(self.submit_btn)
    layout.addWidget(self.result_label)
    self.setLayout(layout)

  def process_input(self):
    # Retrieve text using .text()
    user_text = self.input_box.text()
    self.result_label.setText(f"You typed: {user_text}")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  window = InputWindow()
  window.show()
  sys.exit(app.exec())

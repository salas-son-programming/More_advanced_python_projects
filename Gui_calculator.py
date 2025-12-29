# Import system-specific parameters and functions
import sys

# Import PyQt5 widgets needed to build the GUI
from PyQt5.QtWidgets import (
    QApplication,      # Manages the GUI application's control flow
    QMainWindow,       # Main application window
    QWidget,           # Base class for all UI objects
    QVBoxLayout,       # Vertical layout manager
    QHBoxLayout,       # Horizontal layout manager
    QPushButton,       # Button widget
    QLineEdit          # Single-line text input widget
)


# Calculator class inherits from QMainWindow (main app window)
class calculator(QMainWindow, QWidget):

    def __init__(self):
        # Call the constructor of the parent class
        super().__init__()

        # Set window title
        self.setWindowTitle("Calculator")

        # Set window position and size (x, y, width, height)
        self.setGeometry(700, 300, 1000, 700)

        # Create number buttons
        self.button1 = QPushButton("1", self)
        self.button2 = QPushButton("2", self)
        self.button3 = QPushButton("3", self)
        self.button4 = QPushButton("4", self)
        self.button5 = QPushButton("5", self)
        self.button6 = QPushButton("6", self)
        self.button7 = QPushButton("7", self)
        self.button8 = QPushButton("8", self)
        self.button9 = QPushButton("9", self)
        self.button0 = QPushButton("0", self)

        # Create operator buttons
        self.buttonplus = QPushButton("+", self)
        self.buttonminus = QPushButton("-", self)
        self.buttontime = QPushButton("*", self)
        self.buttondivideby = QPushButton("/", self)
        self.buttonequal = QPushButton("=", self)
        self.buttondot = QPushButton(".", self)

        # Create the display where numbers and results are shown
        self.line_edit = QLineEdit(self)

        # Initialize the user interface layout
        self.initUI()


    def initUI(self):
        # Create a vertical layout (main layout)
        vbox = QVBoxLayout()

        # Set fixed size for the calculator display
        self.line_edit.setFixedSize(200, 50)

        # Add the display to the vertical layout
        vbox.addWidget(self.line_edit)

        # Create a central widget and assign it to the main window
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # First row: 7 8 9 +
        hbox1 = QHBoxLayout()
        hbox1.addWidget(self.button7)
        hbox1.addWidget(self.button8)
        hbox1.addWidget(self.button9)
        hbox1.addWidget(self.buttonplus)

        # Second row: 4 5 6 -
        hbox2 = QHBoxLayout()
        hbox2.addWidget(self.button4)
        hbox2.addWidget(self.button5)
        hbox2.addWidget(self.button6)
        hbox2.addWidget(self.buttonminus)

        # Third row: 1 2 3 *
        hbox3 = QHBoxLayout()
        hbox3.addWidget(self.button1)
        hbox3.addWidget(self.button2)
        hbox3.addWidget(self.button3)
        hbox3.addWidget(self.buttontime)

        # Fourth row: . 0 / =
        hbox4 = QHBoxLayout()
        hbox4.addWidget(self.buttondot)
        hbox4.addWidget(self.button0)
        hbox4.addWidget(self.buttondivideby)
        hbox4.addWidget(self.buttonequal)

        # Add all horizontal layouts to the main vertical layout
        vbox.addLayout(hbox1)
        vbox.addLayout(hbox2)
        vbox.addLayout(hbox3)
        vbox.addLayout(hbox4)

        # Apply the layout to the central widget
        central_widget.setLayout(vbox)

        # Connect each button click to its corresponding function
        self.button1.clicked.connect(self.on_button1_click)
        self.button2.clicked.connect(self.on_button2_click)
        self.button3.clicked.connect(self.on_button3_click)
        self.button4.clicked.connect(self.on_button4_click)
        self.button5.clicked.connect(self.on_button5_click)
        self.button6.clicked.connect(self.on_button6_click)
        self.button7.clicked.connect(self.on_button7_click)
        self.button8.clicked.connect(self.on_button8_click)
        self.button9.clicked.connect(self.on_button9_click)
        self.button0.clicked.connect(self.on_button0_click)
        self.buttonplus.clicked.connect(self.on_buttonplus_click)
        self.buttonminus.clicked.connect(self.on_buttonminus_click)
        self.buttontime.clicked.connect(self.on_buttontime_click)
        self.buttondivideby.clicked.connect(self.on_buttondivide_click)
        self.buttonequal.clicked.connect(self.on_buttonequal_click)


    # Each function below appends the clicked button's value to the display

    def on_button1_click(self):
        self.line_edit.setText(self.line_edit.text() + "1")

    def on_button2_click(self):
        self.line_edit.setText(self.line_edit.text() + "2")

    def on_button3_click(self):
        self.line_edit.setText(self.line_edit.text() + "3")

    def on_button4_click(self):
        self.line_edit.setText(self.line_edit.text() + "4")

    def on_button5_click(self):
        self.line_edit.setText(self.line_edit.text() + "5")

    def on_button6_click(self):
        self.line_edit.setText(self.line_edit.text() + "6")

    def on_button7_click(self):
        self.line_edit.setText(self.line_edit.text() + "7")

    def on_button8_click(self):
        self.line_edit.setText(self.line_edit.text() + "8")

    def on_button9_click(self):
        self.line_edit.setText(self.line_edit.text() + "9")

    def on_button0_click(self):
        self.line_edit.setText(self.line_edit.text() + "0")

    def on_buttonplus_click(self):
        self.line_edit.setText(self.line_edit.text() + "+")

    def on_buttonminus_click(self):
        self.line_edit.setText(self.line_edit.text() + "-")

    def on_buttontime_click(self):
        self.line_edit.setText(self.line_edit.text() + "*")

    def on_buttondivide_click(self):
        self.line_edit.setText(self.line_edit.text() + "/")

    # When "=" is pressed, evaluate the expression and display the result
    def on_buttonequal_click(self):
        current_text = self.line_edit.text()
        result = eval(current_text)   # Evaluate mathematical expression
        self.line_edit.setText(str(result))


# Entry point of the program
if __name__ == "__main__":
    # Create the application object
    app = QApplication(sys.argv)

    # Create the calculator window
    window = calculator()
    window.show()

    # Start the application's event loop
    sys.exit(app.exec_())

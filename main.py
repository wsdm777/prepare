import sys

from PyQt6.QtWidgets import QApplication

from forms.login import LoginWindow


def main():
    app = QApplication([])
    wind = LoginWindow()
    wind.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

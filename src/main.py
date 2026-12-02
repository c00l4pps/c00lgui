import sys

from PySide6.QtWidgets import QApplication, QWidget

def main(args: list[str]):
    app = QApplication(args)

    widget = QWidget()
    widget.resize(800, 600)
    widget.setWindowTitle('c00lgui')

    widget.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main(sys.argv)

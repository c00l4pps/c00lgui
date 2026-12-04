from pathlib import Path
import sys

from PySide6.QtCore import QFile, QIODevice, QResource
from PySide6.QtGui import QIcon
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication

root_dir = Path(__file__).parent

def main(args: list[str]):
    app = QApplication(args)

    ui_file_name = 'mainwindow.ui'
    ui_file = QFile(Path(root_dir, 'ui', ui_file_name))

    if not ui_file.open(QIODevice.OpenModeFlag.ReadOnly):
        raise RuntimeError(f'Cannot open {ui_file_name}: {ui_file.errorString()}')

    loader = QUiLoader()
    window = loader.load(ui_file)
    ui_file.close()

    if not window:
        raise RuntimeError(f'Cannot load UI from {ui_file_name}: {loader.errorString()}')

    window.setWindowTitle('c00lgui')

    app_icon_path = str(Path(root_dir, 'ui', 'app-icon.png'))
    window.setWindowIcon(QIcon(app_icon_path))

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main(sys.argv)

from PyQt6.QtWidgets import QApplication, QWidget
import sys

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Mi primera ventana Qt6")
ventana.resize(400, 300)

ventana.show()
app.exec()

from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QComboBox, QVBoxLayout
import sys
class Ventana2(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejercicio 2")

        self.lbl = QLabel("Selecciona un nombre:")
        self.combo = QComboBox()
        self.combo.addItems(["Ana", "Pedro", "Lucia"])

        self.txtSeleccion = QLineEdit()
        self.combo.currentTextChanged.connect(self.actualizar_texto)

        layout = QVBoxLayout()
        layout.addWidget(self.lbl)
        layout.addWidget(self.combo)
        layout.addWidget(self.txtSeleccion)

        self.setLayout(layout)

    def actualizar_texto(self, texto):
        self.txtSeleccion.setText(texto)

app = QApplication(sys.argv)
ventana = Ventana2()
ventana.show()
app.exec()
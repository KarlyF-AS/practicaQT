from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
import sys

##Ventana vacia
class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejercicio 1")

        self.lbl1 = QLabel("Nombre:")
        self.lbl2 = QLabel("Apellido:")

        self.txtNombre = QLineEdit()
        self.txtApellido = QLineEdit()

        self.btnEnviar = QPushButton("Enviar")
        ##Hacer que el boton imprima algo
        self.btnEnviar.clicked.connect(self.mostrar_texto)

        layout = QVBoxLayout()
        layout.addWidget(self.lbl1)
        layout.addWidget(self.txtNombre)
        layout.addWidget(self.lbl2)
        layout.addWidget(self.txtApellido)
        layout.addWidget(self.btnEnviar)

        self.setLayout(layout)


    ##Creamos la función para que el boton funcione
    def mostrar_texto(self):
        print("Nombre:", self.txtNombre.text())
        print("Apellido:", self.txtApellido.text())

# Bucle de aplicación
app = QApplication(sys.argv)
ventana = Ventana()
ventana.show()
app.exec()
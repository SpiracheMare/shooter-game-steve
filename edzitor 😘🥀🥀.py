from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QListWidget, QHBoxLayout

app = QApplication([])
button = QPushButton("Folder")
button2 = QPushButton("Left")
button3 = QPushButton("Mirror")
button4 = QPushButton("Right")
button5 = QPushButton("B&W")
button6 = QPushButton("Sharpness")
img = QLabel()

main_win= QWidget()
main_win.setWindowTitle('Photo Editor')
vbox = QVBoxLayout()
vbox.addWidget(button)
lista = QListWidget()
vbox.addWidget(lista)

hbox = QHBoxLayout()
hbox.addWidget(button)
hbox.addWidget(button2)
hbox.addWidget(button3)
hbox.addWidget(button4)
hbox.addWidget(button5)
hbox.addWidget(button6)

vbox2 = QVBoxLayout()
vbox2.addWidget(img)

vbox3 = QVBoxLayout()
vbox3.addLayout(vbox2)
vbox3.addLayout(hbox)

ybox=QHBoxLayout()
ybox.addLayout(vbox)
ybox.addLayout(vbox3)

main_win.setLayout(ybox)
main_win.show()
app.exec_()

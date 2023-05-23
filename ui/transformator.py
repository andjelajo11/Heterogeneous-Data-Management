from PyQt5.QtWidgets import QApplication, QDialog, QVBoxLayout, QLabel, QComboBox, QPushButton
import pymysql
from pymongo import MongoClient
import json
from bson import ObjectId

class Transformator(QDialog):
    def __init__(self, parent=None):
        super(Transformator, self).__init__(parent)  # Ispravljena linija
        self.setWindowTitle("Transformacija MySQL baze u MongoDB")
        self.setLayout(QVBoxLayout())

        self.label = QLabel("Izaberite MySQL bazu:")
        self.layout().addWidget(self.label)

        self.combo_box = QComboBox()
        self.layout().addWidget(self.combo_box)

        self.button = QPushButton("Pokreni transformaciju")
        self.button.clicked.connect(self.pokreni_transformaciju)
        self.layout().addWidget(self.button)

        self.mysql_connection = pymysql.connect(
            host='localhost',  # Promeniti ako je potrebno
            user='root',
            password='root'
        )

        self.mongo_client = MongoClient('mongodb://localhost:27017/')  # Promeniti ako je potrebno

        self.ucitaj_mysql_baze()

    def ucitaj_mysql_baze(self):
        self.combo_box.clear()

        mysql_cursor = self.mysql_connection.cursor()
        mysql_cursor.execute("SHOW DATABASES")

        mysql_baze = [rezultat[0] for rezultat in mysql_cursor.fetchall()]
        self.combo_box.addItems(mysql_baze)

    def pokreni_transformaciju(self):
        mysql_baza = self.combo_box.currentText()

        mysql_connection = pymysql.connect(
            host='localhost',  # Promeniti ako je potrebno
            user='root',
            password='root',
            database=mysql_baza
        )

        mongo_db = self.mongo_client[mysql_baza]

        mysql_cursor = mysql_connection.cursor()
        mysql_cursor.execute("SHOW TABLES")
        mysql_tabele = [rezultat[0] for rezultat in mysql_cursor.fetchall()]

        rezultati = {}

        for tabela in mysql_tabele:
            mysql_cursor.execute(f"SELECT * FROM {tabela}")
            rezultat = mysql_cursor.fetchall()

            mongo_kolekcija = mongo_db[tabela]
            kolekcija_rezultati = []
            for red in rezultat:
                dokument = {}
                for i, polje in enumerate(mysql_cursor.description):
                    if isinstance(red[i], ObjectId):
                        dokument[polje[0]] = str(red[i])
                    else:
                        dokument[polje[0]] = red[i]
                mongo_kolekcija.insert_one(dokument)
                kolekcija_rezultati.append(dokument)

            rezultati[tabela] = kolekcija_rezultati

        with open('result.json', 'w') as f:
            json.dump(rezultati, f, default=str, indent=4, separators=(',', ': '))

        self.label.setText("Transformacija završena! Rezultati su zapisani u result.json.")



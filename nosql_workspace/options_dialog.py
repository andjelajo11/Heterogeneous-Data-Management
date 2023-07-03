from PySide2 import QtWidgets
from bson import ObjectId
from pymongo import MongoClient
import mysql.connector

class OptionsDialog(QtWidgets.QDialog):
    def __init__(self, nosql_area):
        super().__init__()
        self.setWindowTitle("Choose an Option")
        self.nosql_area = nosql_area
        options = [
            "Bogdan Dokument",
            "Nemanja Dokument",
            "Nina Dokument",
            "Dusan Dokument",
            "Lena Dokument",
            "Mihajlo Dokument",
            "Andjela Dokument"
        ]

        self.optionComboBox = QtWidgets.QComboBox()
        self.optionComboBox.addItems(options)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(self.handle_submit)

        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.optionComboBox)
        layout.addWidget(submitButton)
        self.setLayout(layout)

    def handle_submit(self):
        selected_option = self.optionComboBox.currentText()

        if selected_option == "Bogdan Dokument":
            self.bogdan_dokument()
        elif selected_option == "Nemanja Dokument":
            self.nemanja_dokument()
        elif selected_option == "Nina Dokument":
            self.nina_dokument()
        elif selected_option == "Dusan Dokument":
            self.dusan_dokument()
        elif selected_option == "Lena Dokument":
            self.lena_dokument()
        elif selected_option == "Mihajlo Dokument":
            self.mihajlo_dokument()
        elif selected_option == "Andjela Dokument":
            self.andjela_dokument()


    def bogdan_dokument(self):
        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Bogdan Dokument")

        layout = QtWidgets.QFormLayout()
        verzijaLineEdit = QtWidgets.QLineEdit()
        kataloskiBrojLineEdit = QtWidgets.QLineEdit()
        layout.addRow("Verzija:", verzijaLineEdit)
        layout.addRow("Kataloski Broj:", kataloskiBrojLineEdit)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(dialog.accept)
        layout.addRow(submitButton)

        dialog.setLayout(layout)
        dialog.exec_()

        if dialog.result() == QtWidgets.QDialog.Accepted:
            verzija = verzijaLineEdit.text()
            kataloski_broj = kataloskiBrojLineEdit.text()

            # Perform actions with verzija and kataloski_broj inputs
            cnx = mysql.connector.connect(user='root', password='707235vr', host='localhost', database='nosql')
            cursor = cnx.cursor()



            # Execute the stored procedure to retrieve the data
            cursor.callproc('bogdan_dokument', [int(verzija), kataloski_broj]) 
            cursor.execute("SELECT * from BOGDAN_DOKUMENT")
            result = cursor.fetchall()


            # Transform the data into the MongoDB document structure
            software_product = {}

            mongo_doc = {
                'softverski_proizvodi': []
            }

            for row in result:
                software_product = {
                    'drzava': row[0],
                    'verzija': row[9],
                    'kataloski broj': row[2],
                    'Tip': row[3],
                    'naziv': row[4],
                    'Sastav': [
                        {
                            'kataloski broj': row[7],
                            'Tip': row[8],
                            'Redni broj': row[16]
                        }
                    ]
                }
                mongo_doc['softverski_proizvodi'].append(software_product)

            # Close the MySQL connection
            doc2 = {
                "_id": ObjectId(),
                "naslov": f"Prikaz struktura slozenih softverskih proizvoda sa verzijom {verzija} i kataloskim brojem {kataloski_broj}",
                "podaci": {
                    "Softverski proizvodi": list(mongo_doc.values())
                }
            }

            client = MongoClient("mongodb://localhost:27017")
            db = client["test"]
            collection = db["softverski_proizvod"]

            collection.insert_one(doc2)
            print(doc2)
            cursor.close()
            cnx.close()
            dokument = "Bogdan Dokument"
            self.nosql_area.docChosen(collection, dokument)

    def handle_submit_dialog(self, dialog, verzija, kataloski_broj):
        dialog.accept()

        # Perform actions with verzija and kataloski_broj inputs
        print(f"Verzija: {verzija}")
        print(f"Kataloski Broj: {kataloski_broj}")

    def nemanja_dokument(self):
        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Nemanja Dokument")

        layout = QtWidgets.QFormLayout()
        drzavaLineEdit = QtWidgets.QLineEdit()
        kompanijaLineEdit = QtWidgets.QLineEdit()
        softverskiProcesLineEdit = QtWidgets.QLineEdit()
        verzijaLineEdit = QtWidgets.QLineEdit()
        layout.addRow("Drzava:", drzavaLineEdit)
        layout.addRow("Kompanija:", kompanijaLineEdit)
        layout.addRow("Softverski proces:", softverskiProcesLineEdit)
        layout.addRow("Verzija:", verzijaLineEdit)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(dialog.accept)
        layout.addRow(submitButton)

        dialog.setLayout(layout)
        dialog.exec_()

        if dialog.result() == QtWidgets.QDialog.Accepted:
            drzava = drzavaLineEdit.text()
            kompanija = kompanijaLineEdit.text()
            softverski_proces = softverskiProcesLineEdit.text()
            verzija = verzijaLineEdit.text()

            cnx = mysql.connector.connect(user='root', password='root', host='localhost', database='nosql')

            cursor = cnx.cursor()

            # Execute the stored procedure to retrieve the data

            cursor.callproc('nemanja_dokument', [drzava, kompanija,softverski_proces,verzija])

            cursor.execute("SELECT * from NEMANJA_DOKUMENT")

            result = cursor.fetchall()





            # Transform the data into the MongoDB document structure

            software_proces = {}




            mongo_doc = {

                'struktura_procesa': []

            }




            for row in result:

                software_proces = {
                    

                    'aktivnost': row[8],

                    'naziv aktivnosti': row[9],

                    'Sastav u verziji': [

                        {

                            'aktivnost u sastavu': row[12],

                            'naziv aktivnosti u sastavu': row[14],

                        }

                    ]

                }

                mongo_doc['struktura_procesa'].append(software_proces)




            # Close the MySQL connection

            doc2 = {

                "_id": ObjectId(),

                "naslov": f"Prikaz strukture softverskog procesa za naziv kompanije {kompanija} za proces  {softverski_proces} sa strukturom aktivnosti u verziji {verzija}" ,

                "podaci": {

                    "Struktura procesa": list(mongo_doc.values())

                }

            }




            client = MongoClient("mongodb://localhost:27017")

            db = client["nosql"]

            collection = db["nemanja_dokument"]




            collection.insert_one(doc2)

            print(doc2)

            cursor.close()

            cnx.close()
            dokument = "Nemanja Dokument"

            self.nosql_area.docChosen(collection, dokument)

    def nina_dokument(self):
        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Nina Dokument")

        layout = QtWidgets.QFormLayout()
        verzijaLineEdit = QtWidgets.QLineEdit()
        kataloskiBrojLineEdit = QtWidgets.QLineEdit()
        layout.addRow("Verzija:", verzijaLineEdit)
        layout.addRow("Kataloski Broj:", kataloskiBrojLineEdit)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(dialog.accept)
        layout.addRow(submitButton)

        dialog.setLayout(layout)
        dialog.exec_()

        if dialog.result() == QtWidgets.QDialog.Accepted:
            verzija = verzijaLineEdit.text()
            kataloski_broj = kataloskiBrojLineEdit.text()

    def dusan_dokument(self):
        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Dusan Dokument")

        layout = QtWidgets.QFormLayout()
        verzijaLineEdit = QtWidgets.QLineEdit()
        kataloskiBrojLineEdit = QtWidgets.QLineEdit()
        layout.addRow("Verzija:", verzijaLineEdit)
        layout.addRow("Kataloski Broj:", kataloskiBrojLineEdit)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(dialog.accept)
        layout.addRow(submitButton)

        dialog.setLayout(layout)
        dialog.exec_()

        if dialog.result() == QtWidgets.QDialog.Accepted:
            verzija = verzijaLineEdit.text()
            kataloski_broj = kataloskiBrojLineEdit.text()

    def lena_dokument(self):
        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Lena Dokument")

        layout = QtWidgets.QFormLayout()
        verzijaLineEdit = QtWidgets.QLineEdit()
        kataloskiBrojLineEdit = QtWidgets.QLineEdit()
        layout.addRow("Verzija:", verzijaLineEdit)
        layout.addRow("Kataloski Broj:", kataloskiBrojLineEdit)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(dialog.accept)
        layout.addRow(submitButton)

        dialog.setLayout(layout)
        dialog.exec_()

        if dialog.result() == QtWidgets.QDialog.Accepted:
            verzija = verzijaLineEdit.text()
            kataloski_broj = kataloskiBrojLineEdit.text()

    def mihajlo_dokument(self):
        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Mihajlo Dokument")

        layout = QtWidgets.QFormLayout()
        idKompanijeLineEdit = QtWidgets.QLineEdit()
        drzavaLineEdit = QtWidgets.QLineEdit()
        layout.addRow("Id kompanije:", idKompanijeLineEdit)
        layout.addRow("Drzava:", drzavaLineEdit)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(dialog.accept)
        layout.addRow(submitButton)

        dialog.setLayout(layout)
        dialog.exec_()

        if dialog.result() == QtWidgets.QDialog.Accepted:
            id_kompanije = idKompanijeLineEdit.text()
            drzava = drzavaLineEdit.text()

            cnx = mysql.connector.connect(user='root', password='root', host='localhost', database='nosqlprimerbaza')
            cursor = cnx.cursor()
            cursor.callproc('mihajlo_dokument', [id_kompanije, drzava])

            cursor.execute("SELECT * from MIHAJLO_DOKUMENT")

            result = cursor.fetchall()

            ps = {}

            mongo_doc = {

                'poslovni_subjekat': [],
                

            }



            for row in result:

                ps = {

                    'drzava': row[0],

                    'id_kompanije': row[2],

                    'naziv_kompanije': row[3],

                    'sediste_kompanije': [

                        {

                            'drzava_kompanije': row[0],

                            'id_naselja': row[5],

                            'naseljeno_mesto_naziv': row[6]

                        }

                    ],
                    'org_jed' : [{
                        'id_kompanije_org' : row[2],
                        'id_org_jed' : row[7],
                        'naziv_org_jed' : row[8],
                        'registar_delatnosti': [

                            {

                                'oznaka_drzave': row[0],

                                'id_reg_del': row[9],

                                'naziv_reg_del': row[10]

                            }
                        ]
                }]

                }
                

                mongo_doc['poslovni_subjekat'].append(ps)


            # Close the MySQL connection

            doc2 = {

                "_id": ObjectId(),

                "naslov": f"Pregled strukture registrovanih delatnosti za kompaniju {id_kompanije} u drzavi {drzava}",

                "podaci": {

                    "Registrovane delatnosti": list(mongo_doc.values())

                }

            }

            client = MongoClient("mongodb://localhost:27017")

            db = client["nosqlprimerbaza"]

            collection = db["mihajlo_dokument"]

            collection.insert_one(doc2)

            print(doc2)

            cursor.close()

            cnx.close()

            dokument = "Mihajlo Dokument"

            self.nosql_area.docChosen(collection, dokument)
            
    def andjela_dokument(self):
        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Andjela Dokument")

        layout = QtWidgets.QFormLayout()
        kompanija_LineEdit = QtWidgets.QLineEdit()
        layout.addRow("Kompanija:", kompanija_LineEdit)

        submitButton = QtWidgets.QPushButton("Submit")
        submitButton.clicked.connect(dialog.accept)
        layout.addRow(submitButton)

        dialog.setLayout(layout)
        dialog.exec_()

        if dialog.result() == QtWidgets.QDialog.Accepted:
            kompanija = kompanija_LineEdit.text()

            # Perform actions with id kompanije inputs
            cnx = mysql.connector.connect(user='root', password='707235vr', host='localhost', database='nosql')
            cursor = cnx.cursor()

            # Execute the stored procedure to retrieve the data
            cursor.callproc('andjela_dokument', [int(kompanija)]) 
            cursor.execute("SELECT * from ANDJELA_DOKUMENT")
            result = cursor.fetchall()


            # Transform the data into the MongoDB document structure
            software_product = {}

            mongo_doc = {
                'organizaciona struktura': []
            }

        # TODO: IZMENITI ROWS!!!!!!!
            
            for row in result:
                slozena_organizaciona_jedinica = {
                    'drzava': row[0],
                    'id_kompanije': row[9],
                    'naziv_kompanije': row[2],
                    'org_jed' : [{
                        'id_kompanije_org' : row[2],
                        'id_org_jed' : row[7],
                        'naziv_org_jed' : row[8],
                        'unutrasnja_organizacija': [
                            {
                                'id_org_jed': row[9],
                                'id_unutrasnje_org_jed': row[0],
                                'naziv_unutrasnje_org_jed': row[10],
                                'jedinica_u_sastavu': row[5]

                            }
                        ]
                }]
                }
                mongo_doc['organizaciona struktura'].append(slozena_organizaciona_jedinica)

            # Close the MySQL connection
            doc2 = {
                "_id": ObjectId(),
                "naslov": f"Prikaz unutrasnje organizacione strukture za kompaniju {kompanija} do nivoa slozenih organizacionih jedinica",
                "podaci": {
                    "Organizaciona struktura": list(mongo_doc.values())
                }
            }

            client = MongoClient("mongodb://localhost:27017")
            db = client["test"]
            collection = db["organizaciona struktura"]

            collection.insert_one(doc2)
            print(doc2)
            cursor.close()
            cnx.close()
            dokument = "Andjela Jovanovic"
            self.nosql_area.docChosen(collection, dokument)

    def handle_submit_dialog(self, dialog, kompanija
                             ):
        dialog.accept()

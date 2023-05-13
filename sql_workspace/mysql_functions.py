import mysql.connector

current_connector = None
current_cursor = None


def connection(host,user,password):
    try:
        mydb = mysql.connector.connect(
        host = host,
        username = user,
        password = password
        
        )
        global current_connection
        current_connection = mydb
        global current_cursor
        current_cursor = current_connection.cursor()
        return mydb
    except mysql.connector.Error as err:
        print("Greska pri konektovanju na bazu!")
        raise

def create_database(mydb, database_name):
    current_cursor = mydb.cursor()
    current_cursor.execute("CREATE DATABASE IF NOT EXISTS {}".format(database_name))  




def show_databases():
    current_cursor.execute("SHOW DATABASES")
    return current_cursor
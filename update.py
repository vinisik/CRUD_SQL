import sqlite3
from main import DB_FILE, TABLE_NAME

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

nome_update = input('Digite o nome para atualizar: ')
id_update = input('Digite o id para atualizar: ')
cursor.execute(
    f'UPDATE {TABLE_NAME} '
    f'SET name="{nome_update}" '
    f'WHERE id = {id_update} '
)
connection.commit()

cursor.execute(
    f'SELECT * FROM {TABLE_NAME} '
)

for row in cursor.fetchall():
    _id, name, altura, idade = row
    print(_id, name, altura, idade)

cursor.close()
connection.close()
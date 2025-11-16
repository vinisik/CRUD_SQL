import sqlite3
from main import DB_FILE, TABLE_NAME

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()


sql = (
    f'INSERT INTO {TABLE_NAME} '
    '(name, idade, altura) '
    'VALUES '
    '(:nome, :idade, :altura)'
)


def inserir_registro():
    nome = input("Nome: ")
    idade = input("Idade: ")
    altura = input("Altura: ")

    cursor.connection.cursor()

    try:
        cursor.execute(sql, {
            'nome': nome,
            'idade': idade,
            'altura': altura
        })
        connection.commit()
        print("Registro inserido com sucesso.")
    finally:
        cursor.close()


inserir_registro()
connection.close()

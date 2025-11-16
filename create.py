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

cursor.executemany(sql, (
    {'nome': 'Joãozinho', 'idade': 20, 'altura': 1.8},
    {'nome': 'Maria', 'idade': 21, 'altura': 1.6},
    {'nome': 'Helena', 'idade': 22, 'altura': 1.7},
    {'nome': 'Joana', 'idade': 23, 'altura': 1.8},
))
connection.commit()

print('Tabela criada')
cursor.execute(
        f'SELECT * FROM {TABLE_NAME} '
    )

for row in cursor.fetchall():
    _id, name, altura, idade = row
    print(_id, name, altura, idade)

cursor.close()
connection.close()
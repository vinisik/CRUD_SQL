import sqlite3

from main import DB_FILE, TABLE_NAME

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

cursor.execute(
    f'DELETE FROM sqlite_sequence WHERE name="{TABLE_NAME}"'
)
connection.commit()

# _id = input('Digite o id a ser deletado: ')
# cursor.execute(
#     f'DELETE FROM {TABLE_NAME} '
#     f'WHERE id = {_id}'
# )
# print(f'entrada {_id} deletada da tabela')
# connection.commit()

# !!!!!!!!! DELETA TODA A TABELA
cursor.execute(
    f'DELETE FROM {TABLE_NAME}'
)
print('Tabela deletada')
connection.commit()
cursor.close()
connection.close()
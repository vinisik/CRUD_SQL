import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk
from pathlib import Path

# Configurações do banco de dados
ROOT_DIR = Path(__file__).parent
DB_FILE = ROOT_DIR / 'db.sqlite3'
TABLE_NAME = 'customers'


def criar_tabela():
    try:
        with sqlite3.connect(DB_FILE) as connection:
            cursor = connection.cursor()
            cursor.execute(
                f'''
                CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    idade INTEGER,
                    altura REAL
                )
                '''
            )
            connection.commit()
    except sqlite3.Error as e:
        messagebox.showerror("Erro no Banco de Dados",
                             f"Erro ao criar tabela: {e}")


def inserir_registro(nome, idade, altura):
    try:
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        sql = 'INSERT INTO customers (name, idade, altura) VALUES'\
              '(:nome, :idade, :altura)'
        print(f"Executando SQL: {sql}")
        print(f"Com parâmetros: nome={nome}, idade={idade}, altura={altura}")
        cursor.execute(sql, {'nome': nome, 'idade': idade, 'altura': altura})
        connection.commit()
        return True, "Registro inserido com sucesso!"
    except sqlite3.Error as e:
        return False, f"Erro ao inserir registro: {e}"


def deletar_registro(id_):
    try:
        with sqlite3.connect(DB_FILE) as connection:
            cursor = connection.cursor()
            sql = f'DELETE FROM {TABLE_NAME} WHERE id = ?'
            cursor.execute(sql, (id_,))
            connection.commit()
            if cursor.rowcount == 0:
                return False, f"Nenhum registro com id {id_} foi encontrado."
            return True, f"Registro com id {id_} deletado com sucesso!"
    except sqlite3.Error as e:
        return False, f"Erro ao deletar registro: {e}"


def buscar_todos_registros():
    """Busca todos os registros da tabela."""
    try:
        with sqlite3.connect(DB_FILE) as connection:
            cursor = connection.cursor()
            cursor.execute(
                f'SELECT id, name, idade, altura FROM {TABLE_NAME} ORDER BY id'
            )
            resultados = cursor.fetchall()
            return resultados
    except sqlite3.Error as e:
        messagebox.showerror("Erro no Banco de Dados",
                             f"Erro ao buscar registros: {e}")
        return []


def atualizar_tabela(tree):
    for item in tree.get_children():
        tree.delete(item)
    for row in buscar_todos_registros():
        tree.insert("", "end", values=row)


def on_inserir_click(entry_nome, entry_idade, entry_altura, tree):
    nome = entry_nome.get().strip()
    idade_str = entry_idade.get().strip()
    altura_str = entry_altura.get().strip()

    if not nome or not idade_str or not altura_str:
        messagebox.showwarning("Campos vazios", "Preencha todos os campos.")
        return

    if not idade_str.isdigit():
        messagebox.showwarning("Valor inválido",
                               "Idade deve ser um número inteiro.")
        return
    try:
        altura_float = float(altura_str.replace(',', '.'))
    except ValueError:
        messagebox.showwarning("Valor inválido",
                               "Altura deve ser um número decimal.")
        return

    sucesso, msg = inserir_registro(nome, int(idade_str), altura_float)
    if sucesso:
        # Removido messagebox.showinfo de sucesso
        entry_nome.delete(0, tk.END)
        entry_idade.delete(0, tk.END)
        entry_altura.delete(0, tk.END)
        atualizar_tabela(tree)
    else:
        messagebox.showerror("Erro", msg)


def on_deletar_click(entry_id, tree):
    id_str = entry_id.get().strip()
    if not id_str.isdigit():
        messagebox.showwarning("ID inválido", "Digite um ID numérico.")
        return

    sucesso, msg = deletar_registro(int(id_str))
    if sucesso:
        # Removido messagebox.showinfo de sucesso
        entry_id.delete(0, tk.END)
        atualizar_tabela(tree)
    else:
        messagebox.showerror("Erro", msg)


def criar_interface():
    criar_tabela()

    janela = tk.Tk()
    janela.title("Gerenciador de Clientes")

    # Campos para inserção
    tk.Label(janela, text="Nome:").grid(row=0, column=0, padx=10, pady=5,
                                        sticky='e')
    entry_nome = tk.Entry(janela)
    entry_nome.grid(row=0, column=1, padx=5)

    tk.Label(janela, text="Idade:").grid(row=1, column=0, padx=10, pady=5,
                                         sticky='e')
    entry_idade = tk.Entry(janela)
    entry_idade.grid(row=1, column=1, padx=5)

    tk.Label(janela, text="Altura:").grid(row=2, column=0, padx=10, pady=5,
                                          sticky='e')
    entry_altura = tk.Entry(janela)
    entry_altura.grid(row=2, column=1, padx=5)

    btn_inserir = tk.Button(
        janela,
        text="Inserir Registro",
        command=lambda: on_inserir_click(entry_nome, entry_idade,
                                         entry_altura, tree)
    )
    btn_inserir.grid(row=3, column=0, columnspan=2, pady=10, padx=10,
                     sticky='ew')

    # Campo para deletar
    tk.Label(janela, text="ID para deletar:").grid(row=4, column=0, padx=10,
                                                   pady=5, sticky='e')
    entry_id = tk.Entry(janela)
    entry_id.grid(row=4, column=1, padx=5)

    btn_deletar = tk.Button(
        janela,
        text="Deletar Registro",
        command=lambda: on_deletar_click(entry_id, tree)
    )
    btn_deletar.grid(row=5, column=0, columnspan=2, pady=10, padx=10,
                     sticky='ew')

    # Treeview para mostrar registros
    colunas = ("ID", "Nome", "Idade", "Altura")
    tree = ttk.Treeview(janela, columns=colunas, show="headings", height=8)
    for col in colunas:
        tree.heading(col, text=col)
        tree.column(col, minwidth=50, width=100, anchor='center')
    tree.grid(row=6, column=0, columnspan=2, padx=10, pady=10, sticky='ew')

    # Preenche a tabela com dados iniciais
    atualizar_tabela(tree)

    janela.mainloop()


if __name__ == '__main__':
    criar_interface()

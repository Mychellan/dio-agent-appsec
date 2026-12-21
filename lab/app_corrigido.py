"""Versão corrigida do app de laboratório: consulta parametrizada."""
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (username TEXT, password TEXT)")
conn.execute("INSERT INTO users VALUES ('admin', 'senha-de-teste')")


def login(username, password):
    # CORREÇÃO: os valores vão separados da consulta, o banco trata como dado.
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    return conn.execute(query, (username, password)).fetchone() is not None


if __name__ == "__main__":
    user = input("Usuário: ")
    pwd = input("Senha: ")
    print("Login OK" if login(user, pwd) else "Login negado")

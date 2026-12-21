"""App de LABORATÓRIO com falha proposital (SQL Injection).
Use apenas na sua máquina, para estudo. Nunca publique em produção."""
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (username TEXT, password TEXT)")
conn.execute("INSERT INTO users VALUES ('admin', 'senha-de-teste')")


def login(username, password):
    # FALHA: o SQL é montado juntando o texto digitado pela pessoa.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    return conn.execute(query).fetchone() is not None


if __name__ == "__main__":
    user = input("Usuário: ")
    pwd = input("Senha: ")
    print("Login OK" if login(user, pwd) else "Login negado")

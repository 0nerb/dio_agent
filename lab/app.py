"""Login de laboratório, vulnerável de propósito.

Use apenas na sua máquina, para estudo. Não publique este servidor.
Rode com `python3 lab/app.py` e abra http://127.0.0.1:8000
"""

import sqlite3
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

FORMULARIO = """<!doctype html>
<meta charset="utf-8">
<title>Login de laboratório</title>
<h1>Login</h1>
<form method="post">
  <input name="usuario" placeholder="Usuário">
  <input name="senha" type="password" placeholder="Senha">
  <button>Entrar</button>
</form>
<p>{mensagem}</p>
"""


def criar_banco():
    """Cria um banco em memória com usuários fictícios."""
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    banco.executemany(
        "INSERT INTO usuarios VALUES (?, ?)",
        [("admin", "senha-ficticia-1"), ("maria", "senha-ficticia-2")],
    )
    return banco


def fazer_login(banco, usuario, senha):
    """Devolve o nome do usuário autenticado ou None."""
    sql = (
        "SELECT usuario FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    linha = banco.execute(sql).fetchone()
    return linha[0] if linha else None


class Pagina(BaseHTTPRequestHandler):
    banco = criar_banco()

    def responder(self, mensagem=""):
        corpo = FORMULARIO.format(mensagem=escape(mensagem)).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        self.responder()

    def do_POST(self):
        tamanho = int(self.headers.get("Content-Length", 0))
        dados = parse_qs(self.rfile.read(tamanho).decode("utf-8"))
        usuario = dados.get("usuario", [""])[0]
        senha = dados.get("senha", [""])[0]
        logado = fazer_login(self.banco, usuario, senha)
        self.responder(f"Bem-vindo, {logado}!" if logado else "Login inválido.")


if __name__ == "__main__":
    print("Servidor de laboratório em http://127.0.0.1:8000 (Ctrl+C para sair)")
    HTTPServer(("127.0.0.1", 8000), Pagina).serve_forever()

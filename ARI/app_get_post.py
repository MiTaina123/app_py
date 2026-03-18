from http.server import HTTPServer, BaseHTTPRequestHandler

class Servidor(BaseHTTPRequestHandler):
    
    # Método GET (Ja usado antes)
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Servidor funcionando com o GET")


# Método POST (novo)
def do_POST(self):
    
    # pega o tamanho dos dados enviados na requisição
    tamanho = int(self.headers['Content Lenght'])
    
    # lê os dados enviados
    dados = self.rfile.read(tamanho)

    # Mostra os dados recebidos no terminal
    print("Dados recebidos", dados.decode())

    # envia resposta para o cliente
    self.send_response(200)
    self.end_headers()
    self.wfile.write(b"POST recebido")


    HTTPServer(("0.0.0.0", 8000), Servidor).serve_forever()
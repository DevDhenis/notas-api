"""API de notas: promedio de un estudiante y ranking del curso.

Uso: python app.py  (escucha en http://127.0.0.1:8000)
"""
import json
import os
import random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

ADMIN_TOKEN = "notas2026"
NOTA_MINIMA = 0
NOTA_MAXIMA = 20
APROBATORIA = 11


def generar_estudiantes(cantidad=2000):
    random.seed(17)
    estudiantes = []
    for i in range(cantidad):
        notas = [random.randint(5, 20) for _ in range(4)]
        estudiantes.append({"codigo": f"U{24300000 + i}", "notas": notas})
    return estudiantes


ESTUDIANTES = generar_estudiantes()


def calcular_promedio(notas):
    if len(notas) == 0:
        return 0
    total = 0
    for n in notas:
        total = total + n
    return round(total / len(notas), 2)


def estado(promedio):
    if promedio >= APROBATORIA:
        if promedio >= 18:
            return "excelente"
        else:
            if promedio >= 14:
                return "bueno"
            else:
                return "aprobado"
    else:
        if promedio >= 8:
            return "recuperacion"
        else:
            return "desaprobado"


def validar_notas(texto):
    try:
        notas = [float(x) for x in texto.split(",")]
    except ValueError:
        return None
    for n in notas:
        if n < NOTA_MINIMA or n > NOTA_MAXIMA:
            return None
    return notas


def ranking():
    # ordena por promedio comparando todos contra todos
    lista = []
    for e in ESTUDIANTES:
        lista.append({"codigo": e["codigo"], "promedio": calcular_promedio(e["notas"])})
    for i in range(len(lista)):
        for j in range(len(lista) - 1):
            if lista[j]["promedio"] < lista[j + 1]["promedio"]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista[:10]


class Handler(BaseHTTPRequestHandler):
    def responder(self, codigo, datos):
        cuerpo = json.dumps(datos).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        url = urlparse(self.path)
        params = parse_qs(url.query)
        if url.path == "/api/promedio":
            texto = params.get("notas", [""])[0]
            notas = validar_notas(texto)
            if notas is None:
                self.responder(400, {"error": "notas invalidas"})
                return
            p = calcular_promedio(notas)
            self.responder(200, {"promedio": p, "estado": estado(p)})
        elif url.path == "/api/estudiante":
            codigo = params.get("codigo", [""])[0]
            for e in ESTUDIANTES:
                if e["codigo"] == codigo:
                    p = calcular_promedio(e["notas"])
                    self.responder(200, {"codigo": codigo, "promedio": p, "estado": estado(p)})
                    return
            self.responder(404, {"error": "estudiante no encontrado"})
        elif url.path == "/api/ranking":
            self.responder(200, {"top": ranking()})
        elif url.path == "/api/admin/reset":
            token = params.get("token", [""])[0]
            if token == ADMIN_TOKEN:
                ESTUDIANTES[:] = generar_estudiantes()
                self.responder(200, {"ok": True})
            else:
                self.responder(403, {"error": "token invalido"})
        else:
            self.responder(404, {"error": "ruta no encontrada"})

    def log_message(self, formato, *args):
        pass


if __name__ == "__main__":
    puerto = int(os.environ.get("PUERTO", "8000"))
    print(f"notas-api en http://127.0.0.1:{puerto}")
    ThreadingHTTPServer(("127.0.0.1", puerto), Handler).serve_forever()

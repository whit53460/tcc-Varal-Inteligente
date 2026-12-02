
from flask import Flask, render_template, jsonify
from datetime import datetime
import serial
import json
import threading
import time

app = Flask(__name__)

dados = {
    "chuva": False,
    "periodo": "Aguardando...",
    "ldr1": 0,
    "ldr2": 0,
    "estado_varal": "Aguardando...",
    "estado_aquecedor": "Aguardando...",
    "s1v": 0,
    "s2s": 90
}

PORTA = "/dev/ttyUSB0"
VELOCIDADE = 9600


def ler_arduino():
    global dados

    while True:
        try:
            print("Tentando conectar ao Arduino...", flush=True)

            with serial.Serial(PORTA, VELOCIDADE, timeout=2) as arduino:
                time.sleep(2)
                print("ARDUINO CONECTADO!", flush=True)

                while True:
                    linha = arduino.readline().decode(
                        "utf-8", errors="ignore"
                    ).strip()

                    if not linha:
                        continue

                    print("LINHA RECEBIDA:", linha, flush=True)

                    try:
                        leitura = json.loads(linha)

                        chuva = leitura["chuva"]
                        hora = datetime.now().hour

                        dados.update({
                            "chuva": chuva,
                            "periodo": "Dia" if 6 <= hora < 18 else "Noite",
                            "ldr1": leitura["ldr1"],
                            "ldr2": leitura["ldr2"],
                            "estado_varal": "Recolhido" if chuva else "Estendido",
                            "estado_aquecedor": "Ligado" if leitura["aquecedor"] else "Desligado",
                            "s1v": leitura["s1v"],
                            "s2s": leitura["s2s"]
                        })

                        print("DADOS ATUALIZADOS:", dados, flush=True)

                    except (json.JSONDecodeError, KeyError, TypeError) as erro:
                        print("ERRO NO JSON:", erro, flush=True)

        except (serial.SerialException, OSError) as erro:
            print("ERRO NA SERIAL:", repr(erro), flush=True)
            time.sleep(3)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/dados")
def receber_dados():
    return jsonify(dados)


if __name__ == "__main__":
    thread = threading.Thread(
        target=ler_arduino,
        daemon=True
    )

    thread.start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )

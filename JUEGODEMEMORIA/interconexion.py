import os
import random
import time

ARCHIVO_COMANDO = "comando.txt"
ARCHIVO_ESTADO = "estado.txt"

# 8 parejas (16 cartas en total)
SIMBOLOS = ["A", "B", "C", "D", "E", "F", "G", "H"] * 2

def iniciar_juego():
    cartas = SIMBOLOS.copy()
    random.shuffle(cartas)
    # Estados posibles: "OCULTA", "VISIBLE", "EMPAREJADA"
    estados = ["OCULTA"] * 16
    return cartas, estados

def guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados):
    tablero_visual = [
        cartas[i] if estados[i] in ("VISIBLE", "EMPAREJADA") else "?"
        for i in range(16)
    ]

    contenido = (
        f"JUGADOR:{jugador}\n"
        f"INTENTOS:{intentos}\n"
        f"PAREJAS:{parejas}\n"
        f"MENSAJE:{mensaje}\n"
        f"TABLERO:{','.join(tablero_visual)}\n"
        f"ESTADOS:{','.join(estados)}\n"
    )

    temporal = ARCHIVO_ESTADO + ".tmp"
    for _ in range(5):
        try:
            with open(temporal, "w", encoding="utf-8") as f:
                f.write(contenido)
            os.replace(temporal, ARCHIVO_ESTADO)  # reemplazo atómico
            return
        except PermissionError:
            time.sleep(0.05)
    print("[ADVERTENCIA] No se pudo escribir el estado.")

def leer_y_borrar_comando():
    for _ in range(5):
        try:
            with open(ARCHIVO_COMANDO, "r", encoding="utf-8") as f:
                linea = f.read().strip()
            os.remove(ARCHIVO_COMANDO)
            return linea
        except PermissionError:
            time.sleep(0.05)
        except FileNotFoundError:
            return ""
    return ""

def main():
    print("=== PUENTE DE INTERCONEXION PYTHON INICIADO ===")
    print("Esperando acciones desde C++ y actualizando interfaz Java...")

    if os.path.exists(ARCHIVO_COMANDO):
        try:
            os.remove(ARCHIVO_COMANDO)
        except PermissionError:
            pass

    cartas, estados = iniciar_juego()
    jugador = "Jugador"
    intentos = 0
    parejas = 0
    mensaje = "Esperando inicio de partida..."

    guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)

    while True:
        if os.path.exists(ARCHIVO_COMANDO):
            linea = leer_y_borrar_comando()
            if not linea:
                time.sleep(0.15)
                continue

            try:
                if linea.startswith("NOMBRE:"):
                    jugador = linea.split(":", 1)[1].strip() or "Jugador"
                    cartas, estados = iniciar_juego()
                    intentos = 0
                    parejas = 0
                    mensaje = f"Turno de {jugador}. Elige dos cartas (1-16)."
                    guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)
                    print(f"[INFO] Nueva partida iniciada para: {jugador}")

                elif linea.startswith("JUGAR:"):
                    datos = linea.split(":", 1)[1].strip()
                    c1_str, c2_str = datos.split(",")
                    c1 = int(c1_str) - 1
                    c2 = int(c2_str) - 1

                    if c1 == c2 or not (0 <= c1 < 16 and 0 <= c2 < 16):
                        mensaje = "Jugada invalida. Elige dos cartas diferentes (1-16)."
                        guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)
                        continue

                    if estados[c1] == "EMPAREJADA" or estados[c2] == "EMPAREJADA":
                        mensaje = "Una de esas cartas ya fue encontrada. Intenta otra."
                        guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)
                        continue

                    # 1. Voltear ambas cartas temporalmente (toggle)
                    intentos += 1
                    estados[c1] = "VISIBLE"
                    estados[c2] = "VISIBLE"
                    mensaje = f"Volteando cartas {c1 + 1} ({cartas[c1]}) y {c2 + 1} ({cartas[c2]})..."
                    guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)
                    print(f"[JUGADA] {jugador} volteo {c1 + 1} y {c2 + 1}")

                    # Pausa para que el jugador vea las cartas en la interfaz Java
                    time.sleep(1.5)

                    # 2. Verificar si forman pareja
                    if cartas[c1] == cartas[c2]:
                        estados[c1] = "EMPAREJADA"
                        estados[c2] = "EMPAREJADA"
                        parejas += 1
                        if parejas == 8:
                            mensaje = f"GANASTE {jugador}! Completaste el tablero en {intentos} intentos."
                        else:
                            mensaje = f"Pareja encontrada ({cartas[c1]})! Llevas {parejas}/8."
                    else:
                        estados[c1] = "OCULTA"
                        estados[c2] = "OCULTA"
                        mensaje = "No coinciden. Sigue intentando."

                    guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)

                elif linea == "REINICIAR":
                    cartas, estados = iniciar_juego()
                    intentos = 0
                    parejas = 0
                    mensaje = f"Tablero reiniciado para {jugador}."
                    guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)
                    print("[INFO] Tablero reiniciado.")

                elif linea == "SALIR":
                    mensaje = "Partida finalizada."
                    guardar_estado(jugador, intentos, parejas, mensaje, cartas, estados)
                    print("[INFO] Cerrando puente de interconexion.")
                    break

            except Exception as e:
                print(f"[ERROR] Procesando comando '{linea}': {e}")

        time.sleep(0.15)

if __name__ == "__main__":
    main()
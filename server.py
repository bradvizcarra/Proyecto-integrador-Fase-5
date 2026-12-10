import socket
import game_logic
import sys

def mostrar_tablero(tablero):
    print("\nTablero actual:")
    for fila in tablero:
        print(" | ".join(fila))
        print("-" * 10)

def iniciar_servidor():
    host = '0.0.0.0'
    puerto = 5000
    
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((host, puerto))
        servidor.listen(1)
        print("Servidor (Jugador 1) esperando conexión...")
        
        conexion, direccion = servidor.accept()
        print(f"¡Jugador 2 conectado desde {direccion}!")
    except Exception as e:
        print(f"Error al iniciar el servidor: {e}")
        return

    tablero = game_logic.crear_tablero()
    jugadas = 0
    
    try:
        while True:
            print("\n--- Tu turno (Jugador 1 - X) ---")
            mostrar_tablero(tablero)
            
            # Usamos try/except para validar la entrada del usuario
            jugada_valida = False
            while not jugada_valida:
                try:
                    fila = int(input("Fila (0-2): "))
                    col = int(input("Columna (0-2): "))
                    es_valida, msg = game_logic.validar_jugada(fila, col, tablero)
                    if es_valida:
                        jugada_valida = True
                    else:
                        print(msg)
                except ValueError:
                    print("Por favor, ingresa solo números.")
            
            game_logic.actualizar_tablero(tablero, fila, col, "X")
            jugadas += 1
            conexion.send(f"{fila},{col}".encode())
            
            estado = game_logic.decidir_fin(tablero, jugadas)
            if estado != 0:
                conexion.send(f"FIN|{estado}".encode())
                break
                
            print("\nEsperando jugada del Jugador 2...")
            try:
                datos_recibidos = conexion.recv(1024).decode()
                if not datos_recibidos:
                    print("\n[AVISO] El cliente se ha desconectado.")
                    break
            except ConnectionResetError:
                print("\n[AVISO] Conexión perdida abruptamente.")
                break
            
            if datos_recibidos.startswith("JUGADA|"):
                coords = datos_recibidos.split("|")[1].split(",")
                f_j2, c_j2 = int(coords[0]), int(coords[1])
                game_logic.actualizar_tablero(tablero, f_j2, c_j2, "O")
                jugadas += 1
                
                estado = game_logic.decidir_fin(tablero, jugadas)
                if estado != 0:
                    conexion.send(f"FIN|{estado}".encode())
                    break
                else:
                    conexion.send("SIGUE".encode())
                    
    except Exception as e:
        print(f"\n[ERROR INESPERADO] El servidor se cerró por seguridad: {e}")
    finally:
        print("Cerrando conexiones...")
        conexion.close()
        servidor.close()

if __name__ == "__main__":
    iniciar_servidor()
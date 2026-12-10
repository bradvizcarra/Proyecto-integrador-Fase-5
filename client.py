import socket
import ast

def mostrar_tablero(tablero):
    print("\nTablero actual:")
    for fila in tablero:
        print(" | ".join(fila))
        print("-" * 10)

def iniciar_cliente():
    host = '192.168.50.11' # Cambia esto si es necesario
    puerto = 5000
    
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print(f"Conectando a {host}:{puerto}...")
        cliente.connect((host, puerto))
        print("¡Conectado al servidor!")
    except Exception as e:
        print(f"Error al conectar: {e}. ¿El servidor está encendido?")
        return
    
    while True:
        try:
            datos = cliente.recv(1024).decode()
            
            if datos.startswith("FIN|"):
                estado = datos.split("|")[1]
                if estado == "1": print("\n¡Ganó el Jugador 1 (X)!")
                elif estado == "2": print("\n¡Ganaste Jugador 2 (O)!")
                elif estado == "3": print("\n¡Empate!")
                break
                
            if datos == "SIGUE":
                coords_str = cliente.recv(1024).decode()
                f, c = map(int, coords_str.split(","))
                print(f"\nEl Jugador 1 jugó en la fila {f}, columna {c}.")
            else:
                f, c = map(int, datos.split(","))
                print(f"\nEl Jugador 1 jugó en la fila {f}, columna {c}.")
                
            # Aquí se pediría al usuario ingresar la jugada
            jugada_valida = False
            while not jugada_valida:
                try:
                    mi_fila = int(input("Tu Fila (0-2): "))
                    mi_col = int(input("Tu Columna (0-2): "))
                    # Validación rápida local
                    if 0 <= mi_fila <= 2 and 0 <= mi_col <= 2:
                        jugada_valida = True
                    else:
                        print("Fuera de rango.")
                except ValueError:
                    print("Ingresa números válidos.")
            
            cliente.send(f"JUGADA|{mi_fila},{mi_col}".encode())
            
        except Exception as e:
            print(f"\n[AVISO] Se perdió la conexión con el servidor: {e}")
            break
            
    print("Juego terminado.")
    cliente.close()

if __name__ == "__main__":
    iniciar_cliente()
# juego.py · Menú Centralizado (Fase 5)
import juego_grafico
import subprocess
import sys

def main():
    while True:
        print("\n==================================")
        print("   TRES EN RAYA - MENÚ PRINCIPAL")
        print("==================================")
        print("1. Jugar en modo Local (Gráfico)")
        print("2. Jugar en modo Multijugador (Red)")
        print("3. Salir")
        
        opcion = input("Elige una opción (1, 2 o 3): ")
        
        if opcion == "1":
            print("Abriendo ventana gráfica...")
            juego_grafico.iniciar_juego_grafico()
        elif opcion == "2":
            print("\n--- MODO MULTIJUGADOR ---")
            print("1. Crear Servidor (Jugador 1 - X)")
            print("2. Conectarse como Cliente (Jugador 2 - O)")
            rol = input("Elige tu rol (1 o 2): ")
            
            if rol == "1":
                print("Iniciando servidor gráfico...")
                subprocess.run([sys.executable, "server_grafico.py"])
            elif rol == "2":
                print("Conectando como cliente gráfico...")
                subprocess.run([sys.executable, "client_grafico.py"])
            else:
                print("Rol inválido.")
        elif opcion == "3":
            print("¡Gracias por jugar!")
            break
        else:
            print("Opción inválida. Elige 1, 2 o 3.")

if __name__ == "__main__":
    main()
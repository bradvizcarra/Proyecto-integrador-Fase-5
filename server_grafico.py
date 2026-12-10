# server_grafico.py · Servidor Multijugador Gráfico (Fase 5)
import pygame
import socket
import sys
import game_logic

def iniciar_servidor_grafico():
    pygame.init()
    pygame.mixer.init()

    BLANCO = (255, 255, 255)
    NEGRO = (0, 0, 0)
    GRIS_CLARO = (180, 180, 180)
    GRIS_BOTON = (200, 200, 200)
    ROJO = (255, 50, 50)
    AZUL = (50, 150, 255)
    
    ANCHO, ALTO = 800, 700
    TAMANO_CASILLA = 600 // 3
    MARGEN_X = (ANCHO - 600) // 2
    MARGEN_Y = (ALTO - 600) // 2

    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Tres en Raya - Servidor (Jugador 1)")

    try:
        fondo_img = pygame.image.load("fondo.jpeg")
        fondo_img = pygame.transform.scale(fondo_img, (ANCHO, ALTO))
    except:
        fondo_img = None

    fuente_titulo = pygame.font.Font(None, 80)
    fuente_fichas = pygame.font.Font(None, 150)
    fuente_texto = pygame.font.Font(None, 40)
    fuente_botones = pygame.font.Font(None, 40)

    host = '0.0.0.0'
    puerto = 5000
    print("Esperando conexión del Jugador 2...")
    
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((host, puerto))
        servidor.listen(1)
        conexion, direccion = servidor.accept()
        print(f"¡Jugador 2 conectado desde {direccion}!")
    except Exception as e:
        print(f"\n[ERROR FATAL] No se pudo iniciar el servidor: {e}")
        pygame.quit()
        return

    tablero = game_logic.crear_tablero()
    turno = 1
    jugadas = 0
    juego_terminado = False
    mensaje_final = ""
    
    def dibujar_tablero():
        if fondo_img: pantalla.blit(fondo_img, (0, 0))
        else: pantalla.fill((30, 30, 50))
        
        pygame.draw.rect(pantalla, GRIS_CLARO, (MARGEN_X, MARGEN_Y, 600, 600))
        pygame.draw.line(pantalla, NEGRO, (MARGEN_X + TAMANO_CASILLA, MARGEN_Y), (MARGEN_X + TAMANO_CASILLA, MARGEN_Y + 600), 5)
        pygame.draw.line(pantalla, NEGRO, (MARGEN_X + TAMANO_CASILLA * 2, MARGEN_Y), (MARGEN_X + TAMANO_CASILLA * 2, MARGEN_Y + 600), 5)
        pygame.draw.line(pantalla, NEGRO, (MARGEN_X, MARGEN_Y + TAMANO_CASILLA), (MARGEN_X + 600, MARGEN_Y + TAMANO_CASILLA), 5)
        pygame.draw.line(pantalla, NEGRO, (MARGEN_X, MARGEN_Y + TAMANO_CASILLA * 2), (MARGEN_X + 600, MARGEN_Y + TAMANO_CASILLA * 2), 5)

    def dibujar_fichas():
        for f in range(3):
            for c in range(3):
                valor = tablero[f][c]
                if valor in ["X", "O"]:
                    x = MARGEN_X + c * TAMANO_CASILLA + TAMANO_CASILLA // 2
                    y = MARGEN_Y + f * TAMANO_CASILLA + TAMANO_CASILLA // 2
                    color = ROJO if valor == "X" else AZUL
                    texto = fuente_fichas.render(valor, True, color)
                    pantalla.blit(texto, texto.get_rect(center=(x, y)))

    def dibujar_boton_salir():
        rect = pygame.Rect(300, 620, 200, 50)
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        
        hover = rect.collidepoint(mouse)
        
        if hover:
            pygame.draw.rect(pantalla, BLANCO, rect)
            if click[0] == 1:
                pygame.time.delay(200)
                return True
        else:
            pygame.draw.rect(pantalla, GRIS_BOTON, rect)
            
        texto = fuente_botones.render("Salir", True, NEGRO)
        pantalla.blit(texto, (rect.centerx - texto.get_width()//2, rect.centery - texto.get_height()//2))
        return False

    ejecutando = True
    while ejecutando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False

            if evento.type == pygame.MOUSEBUTTONDOWN and not juego_terminado and turno == 1:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                columna = (mouse_x - MARGEN_X) // TAMANO_CASILLA
                fila = (mouse_y - MARGEN_Y) // TAMANO_CASILLA
                
                if 0 <= columna <= 2 and 0 <= fila <= 2:
                    es_valida, msg = game_logic.validar_jugada(fila, columna, tablero)
                    if es_valida:
                        game_logic.actualizar_tablero(tablero, fila, columna, "X")
                        jugadas += 1
                        turno = 2
                        conexion.send(f"{fila},{columna}".encode())
                        
                        estado = game_logic.decidir_fin(tablero, jugadas)
                        if estado != 0:
                            juego_terminado = True
                            conexion.send(f"FIN|{estado}".encode())
                            mensaje_final = "¡Ganaste!" if estado == 1 else ("Perdiste" if estado == 2 else "Empate")

        if turno == 2 and not juego_terminado:
            dibujar_tablero()
            dibujar_fichas()
            texto_turno = fuente_texto.render("Esperando al Jugador 2...", True, BLANCO)
            pantalla.blit(texto_turno, (20, 20))
            pygame.display.flip()

            try:
                datos = conexion.recv(1024).decode()
                if datos.startswith("JUGADA|"):
                    coords = datos.split("|")[1].split(",")
                    f, c = int(coords[0]), int(coords[1])
                    game_logic.actualizar_tablero(tablero, f, c, "O")
                    jugadas += 1
                    turno = 1
                    
                    estado = game_logic.decidir_fin(tablero, jugadas)
                    if estado != 0:
                        juego_terminado = True
                        conexion.send(f"FIN|{estado}".encode())
                        mensaje_final = "¡Ganaste!" if estado == 1 else ("Perdiste" if estado == 2 else "Empate")
                elif datos.startswith("FIN|"):
                    juego_terminado = True
            except:
                print("Jugador 2 desconectado.")
                ejecutando = False

        dibujar_tablero()
        dibujar_fichas()
        
        if turno == 1 and not juego_terminado:
            texto_turno = fuente_texto.render("Tu turno (Jugador 1 - X)", True, BLANCO)
            pantalla.blit(texto_turno, (20, 20))
            
        if juego_terminado:
            texto_fin = fuente_titulo.render(mensaje_final, True, BLANCO)
            pantalla.blit(texto_fin, (ANCHO//2 - texto_fin.get_width()//2, 50))
            # Botón para cerrar la ventana
            if dibujar_boton_salir():
                ejecutando = False

        pygame.display.flip()

    conexion.close()
    servidor.close()
    pygame.quit()

if __name__ == "__main__":
    iniciar_servidor_grafico()
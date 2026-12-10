# client_grafico.py · Cliente Multijugador Gráfico (Fase 5)
import pygame
import socket
import sys
import game_logic

def iniciar_cliente_grafico():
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
    pygame.display.set_caption("Tres en Raya - Cliente (Jugador 2)")

    try:
        fondo_img = pygame.image.load("fondo.jpeg")
        fondo_img = pygame.transform.scale(fondo_img, (ANCHO, ALTO))
    except:
        fondo_img = None

    fuente_titulo = pygame.font.Font(None, 80)
    fuente_fichas = pygame.font.Font(None, 150)
    fuente_texto = pygame.font.Font(None, 40)
    fuente_botones = pygame.font.Font(None, 40)

    host = '192.168.50.11' # ¡CAMBIA ESTO POR LA IP DEL SERVIDOR!
    puerto = 5000
    
    print(f"Conectando al servidor {host}...")
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        cliente.connect((host, puerto))
        print("¡Conectado!")
    except Exception as e:
        print(f"Error al conectar: {e}")
        return

    tablero = game_logic.crear_tablero()
    turno = 2 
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

            if evento.type == pygame.MOUSEBUTTONDOWN and not juego_terminado and turno == 2:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                columna = (mouse_x - MARGEN_X) // TAMANO_CASILLA
                fila = (mouse_y - MARGEN_Y) // TAMANO_CASILLA
                
                if 0 <= columna <= 2 and 0 <= fila <= 2:
                    es_valida, msg = game_logic.validar_jugada(fila, columna, tablero)
                    if es_valida:
                        game_logic.actualizar_tablero(tablero, fila, columna, "O")
                        jugadas += 1
                        turno = 1
                        cliente.send(f"JUGADA|{fila},{columna}".encode())
                        
                        estado = game_logic.decidir_fin(tablero, jugadas)
                        if estado != 0:
                            juego_terminado = True
                            mensaje_final = "¡Ganaste!" if estado == 2 else ("Perdiste" if estado == 1 else "Empate")

        if turno == 1 and not juego_terminado:
            dibujar_tablero()
            dibujar_fichas()
            texto_turno = fuente_texto.render("Esperando al Jugador 1...", True, BLANCO)
            pantalla.blit(texto_turno, (20, 20))
            pygame.display.flip()

            try:
                datos = cliente.recv(1024).decode()
                if datos.startswith("FIN|"):
                    estado = datos.split("|")[1]
                    if estado == "1": mensaje_final = "Perdiste"
                    elif estado == "2": mensaje_final = "¡Ganaste!"
                    elif estado == "3": mensaje_final = "Empate"
                    juego_terminado = True
                else:
                    f, c = map(int, datos.split(","))
                    game_logic.actualizar_tablero(tablero, f, c, "X")
                    jugadas += 1
                    turno = 2
                    
                    estado = game_logic.decidir_fin(tablero, jugadas)
                    if estado != 0:
                        juego_terminado = True
                        mensaje_final = "¡Ganaste!" if estado == 2 else ("Perdiste" if estado == 1 else "Empate")
            except:
                print("Servidor desconectado.")
                ejecutando = False

        dibujar_tablero()
        dibujar_fichas()
        
        if turno == 2 and not juego_terminado:
            texto_turno = fuente_texto.render("Tu turno (Jugador 2 - O)", True, BLANCO)
            pantalla.blit(texto_turno, (20, 20))
            
        if juego_terminado:
            texto_fin = fuente_titulo.render(mensaje_final, True, BLANCO)
            pantalla.blit(texto_fin, (ANCHO//2 - texto_fin.get_width()//2, 50))
            # Botón para cerrar la ventana
            if dibujar_boton_salir():
                ejecutando = False

        pygame.display.flip()

    cliente.close()
    pygame.quit()

if __name__ == "__main__":
    iniciar_cliente_grafico()
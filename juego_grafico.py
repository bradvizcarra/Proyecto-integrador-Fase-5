# juego_grafico.py · Interfaz visual (Fase 5)
import pygame
import sys
import game_logic

def iniciar_juego_grafico():
    pygame.init()
    pygame.mixer.init()

    BLANCO = (255, 255, 255)
    NEGRO = (0, 0, 0)
    GRIS = (200, 200, 200)
    GRIS_TABLERO = (180, 180, 180) # <--- Gris medio, cómodo a la vista y resalta los colores
    VERDE = (50, 200, 100)
    ROJO = (255, 50, 50)
    AZUL = (50, 150, 255)
    FONDO_MENU = (30, 30, 50)

    ANCHO, ALTO = 800, 700
    TAMANO_CASILLA = 600 // 3
    MARGEN_X = (ANCHO - 600) // 2
    MARGEN_Y = (ALTO - 600) // 2

    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Tres en Raya - CodePlay")

    try:
        fondo_img = pygame.image.load("fondo.jpeg")
        fondo_img = pygame.transform.scale(fondo_img, (ANCHO, ALTO))
    except:
        fondo_img = None

    fuente_titulo = pygame.font.Font(None, 80)
    fuente_botones = pygame.font.Font(None, 40)
    fuente_fichas = pygame.font.Font(None, 150)
    fuente_texto = pygame.font.Font(None, 35)

    try:
        sonido_click = pygame.mixer.Sound("click.wav")
        volumen = 0.5
        sonido_click.set_volume(volumen)
    except:
        sonido_click = None
        volumen = 0.5

    estado = 0 
    tablero = game_logic.crear_tablero()
    turno = 1
    ficha = "X"
    jugadas = 0
    juego_terminado = False
    mensaje_final = ""
    color_x = ROJO
    color_o = AZUL

    def reiniciar_juego():
        nonlocal tablero, turno, ficha, jugadas, juego_terminado, mensaje_final
        tablero = game_logic.crear_tablero()
        turno = 1
        ficha = "X"
        jugadas = 0
        juego_terminado = False
        mensaje_final = ""

    def dibujar_fondo():
        if fondo_img: pantalla.blit(fondo_img, (0, 0))
        else: pantalla.fill(FONDO_MENU)

    def dibujar_boton(texto, x, y, ancho, alto, color_fondo, color_texto):
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        hover = x < mouse[0] < x + ancho and y < mouse[1] < y + alto
        if hover:
            pygame.draw.rect(pantalla, color_texto, (x, y, ancho, alto))
            texto_render = fuente_botones.render(texto, True, color_fondo)
            if click[0] == 1:
                pygame.time.delay(200)
                return True
        else:
            pygame.draw.rect(pantalla, color_fondo, (x, y, ancho, alto))
            texto_render = fuente_botones.render(texto, True, color_texto)
        pantalla.blit(texto_render, (x + (ancho - texto_render.get_width()) // 2, y + (alto - texto_render.get_height()) // 2))
        return False

    def dibujar_tablero():
        # --- AQUI ESTA EL NUEVO COLOR DE TABLERO ---
        pygame.draw.rect(pantalla, GRIS_TABLERO, (MARGEN_X, MARGEN_Y, 600, 600))
        
        # Las líneas del tablero las dejamos negras para que se vean bien sobre el gris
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
                    color = color_x if valor == "X" else color_o
                    texto = fuente_fichas.render(valor, True, color)
                    rect = texto.get_rect(center=(x, y))
                    pantalla.blit(texto, rect)

    def mostrar_mensaje(texto):
        fuente_final = pygame.font.Font(None, 70)
        texto_render = fuente_final.render(texto, True, NEGRO)
        rect = texto_render.get_rect(center=(ANCHO // 2, ALTO // 2))
        pygame.draw.rect(pantalla, GRIS, rect.inflate(20, 20))
        pantalla.blit(texto_render, rect)

    ejecutando = True
    while ejecutando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False

            if evento.type == pygame.KEYDOWN and estado == 2:
                if evento.key == pygame.K_ESCAPE:
                    estado = 0
                    reiniciar_juego()

            if evento.type == pygame.MOUSEBUTTONDOWN and estado == 2 and not juego_terminado:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                columna = (mouse_x - MARGEN_X) // TAMANO_CASILLA
                fila = (mouse_y - MARGEN_Y) // TAMANO_CASILLA
                
                if 0 <= columna <= 2 and 0 <= fila <= 2:
                    es_valida, mensaje = game_logic.validar_jugada(fila, columna, tablero)
                    
                    if es_valida:
                        game_logic.actualizar_tablero(tablero, fila, columna, ficha)
                        if sonido_click: sonido_click.play()
                        jugadas += 1
                        estado_fin = game_logic.decidir_fin(tablero, jugadas)
                        
                        if estado_fin == 1:
                            mensaje_final = "¡Ganó el Jugador 1 (X)!"
                            juego_terminado = True
                        elif estado_fin == 2:
                            mensaje_final = "¡Ganó el Jugador 2 (O)!"
                            juego_terminado = True
                        elif estado_fin == 3:
                            mensaje_final = "¡Empate!"
                            juego_terminado = True
                        else:
                            turno = 2 if turno == 1 else 1
                            ficha = "X" if turno == 1 else "O"

        if estado == 0:
            dibujar_fondo()
            titulo = fuente_titulo.render("TRES EN RAYA", True, BLANCO)
            pantalla.blit(titulo, (ANCHO//2 - titulo.get_width()//2, 100))
            if dibujar_boton("Jugar", 300, 280, 200, 60, VERDE, BLANCO):
                reiniciar_juego()
                estado = 2
            if dibujar_boton("Configuración", 300, 380, 200, 60, GRIS, NEGRO):
                estado = 1
            if dibujar_boton("Salir", 300, 480, 200, 60, ROJO, BLANCO):
                ejecutando = False

        elif estado == 1:
            dibujar_fondo()
            titulo = fuente_titulo.render("CONFIGURACIÓN", True, BLANCO)
            pantalla.blit(titulo, (ANCHO//2 - titulo.get_width()//2, 70))
            texto_vol = fuente_texto.render(f"Volumen: {int(volumen * 100)}%", True, BLANCO)
            pantalla.blit(texto_vol, (ANCHO//2 - texto_vol.get_width()//2, 200))
            
            if pygame.mouse.get_pressed()[0]:
                mouse_x = pygame.mouse.get_pos()[0]
                if 200 < pygame.mouse.get_pos()[1] < 250:
                    volumen = (mouse_x - 250) / 300
                    volumen = max(0.0, min(1.0, volumen))
                    if sonido_click: sonido_click.set_volume(volumen)

            pygame.draw.rect(pantalla, GRIS, (250, 240, 300, 20))
            pygame.draw.rect(pantalla, VERDE, (250, 240, int(300 * volumen), 20))
            texto_col = fuente_texto.render("Colores del tablero:", True, BLANCO)
            pantalla.blit(texto_col, (ANCHO//2 - texto_col.get_width()//2, 320))
            
            if dibujar_boton("Rojo/Azul", 60, 380, 200, 50, color_x, BLANCO):
                color_x = (255, 50, 50); color_o = (50, 150, 255)
            if dibujar_boton("Morado/Rosa", 300, 380, 200, 50, color_x, BLANCO):
                color_x = (150, 0, 150); color_o = (255, 105, 180)
            if dibujar_boton("Verde/Naranja", 540, 380, 200, 50, color_x, BLANCO):
                color_x = (0, 200, 0); color_o = (255, 140, 0)

            if dibujar_boton("Volver al Menú", 300, 500, 200, 60, AZUL, BLANCO):
                estado = 0

        elif estado == 2:
            dibujar_fondo()
            dibujar_tablero()
            dibujar_fichas()
            texto_turno = fuente_texto.render(f"Turno del Jugador: {ficha}", True, BLANCO)
            pantalla.blit(texto_turno, (20, 20))
            
            if juego_terminado:
                mostrar_mensaje(mensaje_final)
                if dibujar_boton("Volver al Menú", 300, 620, 200, 50, AZUL, BLANCO):
                    reiniciar_juego()
                    estado = 0

        pygame.display.flip()

    pygame.quit()
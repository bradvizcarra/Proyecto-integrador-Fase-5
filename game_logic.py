# game_logic.py · Lógica con Matriz de 2 dimensiones (Fase 5)

def crear_tablero():
    """Crea y devuelve una matriz 3x3 (lista de listas) con los números del 1 al 9."""
    return [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]

def validar_jugada(fila, columna, tablero):
    """
    Valida la jugada usando índices de la matriz (fila 0-2, columna 0-2).
    Devuelve (True, mensaje) si es válida, o (False, mensaje_error).
    """
    if fila < 0 or fila > 2 or columna < 0 or columna > 2:
        return False, "Posición fuera del tablero."
        
    if tablero[fila][columna] in ["X", "O"]:
        return False, "Casilla ocupada. Elige otra."
        
    return True, "Válida"

def actualizar_tablero(tablero, fila, columna, ficha):
    """Coloca la ficha en la fila y columna indicadas."""
    tablero[fila][columna] = ficha
    return tablero

def decidir_fin(tablero, jugadas):
    """
    Decide el fin de la partida revisando la matriz.
    Devuelve 0 (continúa), 1 (gana X), 2 (gana O) o 3 (empate).
    """
    # Revisar filas
    for f in range(3):
        if tablero[f][0] == tablero[f][1] == tablero[f][2] and tablero[f][0] in ["X", "O"]:
            return 1 if tablero[f][0] == "X" else 2
            
    # Revisar columnas
    for c in range(3):
        if tablero[0][c] == tablero[1][c] == tablero[2][c] and tablero[0][c] in ["X", "O"]:
            return 1 if tablero[0][c] == "X" else 2
            
    # Revisar diagonales
    if tablero[0][0] == tablero[1][1] == tablero[2][2] and tablero[0][0] in ["X", "O"]:
        return 1 if tablero[0][0] == "X" else 2
    if tablero[0][2] == tablero[1][1] == tablero[2][0] and tablero[0][2] in ["X", "O"]:
        return 1 if tablero[0][2] == "X" else 2

    # Empate
    if jugadas == 9:
        return 3
        
    return 0
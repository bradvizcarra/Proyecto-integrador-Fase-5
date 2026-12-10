# Tres en raya (CodePlay)

Proyecto integrador de primer nivel · Lógica de Programación · UIDE · Paralelo B
**Fase 5: Pruebas**

Juego por turnos para dos jugadores con modo local, versión gráfica con Pygame y modo multijugador cliente-servidor en red LAN.

## Integrantes

- Marshall Rivadeneira
- Brad Vizcarra

## Cómo ejecutarlo

Requiere Python 3. Para la versión gráfica: `pip install pygame-ce`.

```
python juego.py            (modo local, por terminal)
python juego_grafico.py    (modo local, con ventana)
python server.py           (modo red, Jugador 1)
python client.py           (modo red, Jugador 2)
```

En red: se ejecuta primero el servidor y luego el cliente. En `client.py` se cambia `HOST` por la IP de la máquina del servidor; el puerto es 5000.

## Estructura del repositorio

| Archivo | Qué hace | Estado |
|---|---|---|
| `juego.py` | Menú y partida local por terminal | Terminado |
| `juego_grafico.py` | Versión con ventana (Pygame) | Terminado |
| `game_logic.py` | Lógica del juego en funciones, sin `input()` ni `print()` | Terminado |
| `server.py` | Servidor (Jugador 1) | Terminado |
| `client.py` | Cliente (Jugador 2) | Terminado |
| `click.wav`, `fondo.jpg.jpeg` | Sonido y fondo de la versión gráfica | Incluidos |

## Cambios desde la Fase 4

- Se agregó la versión gráfica `juego_grafico.py`.
- Las conversiones de entradas numéricas usan `try/except ValueError`. [Confirmar en el código]
- El servidor detecta la desconexión del cliente, muestra un aviso y termina sin error. [Confirmar en el código]
- Se corrigió `validar_jugada` para que caracteres como «²» no provoquen un error.
- Se documentaron las pruebas y los errores encontrados en el documento de pruebas (PDF).

## Pruebas

El plan de pruebas, el registro de errores y el manejo de errores están en `PI_Fase5_Logica_CodePlay.pdf`.

## Infografía

[Infografía del diseño centrado en el usuario](https://canva.link/i4r4mowzs8a6mig)

## Video demostrativo

[Enlace al video](https://drive.google.com/file/d/1d_1c2S1mF9_W5ZcS4QMk62Zk2VOoZ1gZ/view?usp=sharing) (partida completa en modo local con jugadas inválidas y partida en red entre las dos máquinas virtuales).

## Licencia

Este proyecto se distribuye bajo la licencia MIT. El texto completo está en el archivo `LICENSE`.

## Declaración de autoría

Declaramos que el código de este repositorio fue escrito por los integrantes del equipo, salvo los recursos citados en la sección «Créditos».

## Créditos

| Recurso (código, librería, imagen…) | Autor o fuente | Dónde se usa | Licencia |
|---|---|---|---|
| Biblioteca estándar de Python (`socket`, `ast`) | Python Software Foundation | `server.py`, `client.py` | PSF License |
| pygame-ce | Comunidad de pygame-ce | `juego_grafico.py` | LGPL |
| `click.wav` | Universal Music Group / Rammstein | `juego_grafico.py` | Todos los derechos reservados (Copyright) |
| `fondo.jpg.jpeg` | Freepik | `juego_grafico.py` | Licencia Gratuita de Freepik (con atribución) |
| Código de terceros | Ninguno | — | — |

### Uso de IA

| Herramienta | Para qué la usamos | Qué revisamos o cambiamos nosotros |
|---|---|---|
| Claude | Verificar que los códigos se ejecuten y den el resultado esperado; revisar la lógica y el cliente-servidor; preparar la infografía | Revisamos que el juego se pueda jugar mediante la red y que no existan fallos de conexión entre estas, que los usuarios puedan jugar tranquilamente sin ninguna dificultad y sea facil de entender. |
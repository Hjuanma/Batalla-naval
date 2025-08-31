from enum import Enum

class Ship_Status(Enum):
    """
    Enum que representa el estado de un barco.
    """
    UNUSED = 1      # No colocado en el tablero
    ONBOARD = 2     # Colocado en el tablero
    SUNKEN = 3      # Hundido

class Game_Status(Enum):
    """
    Enum que representa el estado de la partida.
    """
    ONGOING = 1
    PLAYER1_WON = 2
    PLAYER2_WON = 3
    DRAW = 4

class Cell_Status(Enum):
    """
    Enum que representa el estado de una celda en el tablero.
    """
    EMPTY = 1
    MISS = 2
    HIT = 3
    ACORAZADO = 4
    SUBMARINO = 5
    DESTRUCTOR = 6

class Ship_Type(Enum):
    """
    Enum que representa los tipos de barcos y su tamaño.
    """
    ACORAZADO = 4
    SUBMARINO = 3
    DESTRUCTOR = 2

class Ship_Orientation(Enum):
    """
    Enum que representa la orientación de los barcos.
    """
    HORIZONTAL = 1
    VERTICAL = 2

class Ship_Owner(Enum):
    """
    Enum que representa el dueño del barco.
    """
    PLAYER1 = 1
    PLAYER2 = 2
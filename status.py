from enum import Enum

class Ship_Status(Enum):
    UNUSED = 1
    ONBOARD = 2
    SUNKEN = 3

class Game_Status(Enum):
    ONGOING = 1
    PLAYER1_WON = 2
    PLAYER2_WON = 3
    DRAW = 4

class Cell_Status(Enum):
    EMPTY = 1
    MISS = 2
    HIT = 3
    ACORAZADO = 4
    SUBMARINO = 5
    DESTRUCTOR = 6


class Ship_Type(Enum):
    ACORAZADO = 4
    SUBMARINO = 3
    DESTRUCTOR = 2

class Ship_Orientation(Enum):
    HORIZONTAL = 1
    VERTICAL = 2

class Ship_Owner(Enum):
    PLAYER1 = 1
    PLAYER2 = 2
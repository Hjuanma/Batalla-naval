from board_cell import Board_Cell

class Board:
    """
    Clase que representa el tablero del juego Batalla Naval.
    Permite gestionar las celdas, colocar barcos y verificar el estado del juego.
    """
    
    def __init__(self):
        """Inicializa el tablero con celdas vacías."""
        self._board = [[Board_Cell(x, y) for x in range(10)] for y in range(10)]

    def display(self):
        """Muestra el tablero en la consola."""
        print("  " + " ".join(str(x) for x in range(10)))
        for y in range(10):
            row = [f"{self._board[y][x]}" for x in range(10)]
            print(f"{y} " + " ".join(row))
        print()

    def get_cell(self, x: int, y: int) -> Board_Cell:
        """Obtiene una celda específica del tablero."""
        return self._board[y][x]
    
    def set_cell_status(self, x: int, y: int, status):
        """Establece el estado de una celda específica del tablero."""
        self._board[y][x].status = status

    def reset(self):
        """Reinicia el tablero a su estado inicial."""
        self._board = [[Board_Cell(x, y) for x in range(10)] for y in range(10)]
    
 
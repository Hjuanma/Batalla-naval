from status import Cell_Status

class Board_Cell:
    """
    Clase que representa una celda del tablero.
    Almacena la posición (x, y) y el estado de la celda.
    """

    @property
    def position_x(self) -> int:
        """Propiedad para obtener la coordenada X de la celda."""
        return self._position_x
    @position_x.setter
    def position_x(self, value):
        """Propiedad para establecer la coordenada X de la celda."""
        self._position_x = value

    @property
    def position_y(self) -> int:
        """Propiedad para obtener la coordenada Y de la celda."""
        return self._position_y
    @position_y.setter
    def position_y(self, value):
        """Propiedad para establecer la coordenada Y de la celda."""
        self._position_y = value

    @property
    def status(self):
        """Propiedad para obtener el estado de la celda."""
        return self._status
    @status.setter
    def status(self, value):
        """Propiedad para establecer el estado de la celda."""
        self._status = value

    def __init__(self, position_x: int, position_y: int, status: Cell_Status = Cell_Status.EMPTY):
        """
        Inicializa la celda con su posición y estado.
        """
        self._position_x = position_x
        self._position_y = position_y
        self._status = status
        
    def __str__(self) -> str:
        """
        Devuelve una representación en texto del estado de la celda.
        """
        match self._status:
            case Cell_Status.MISS:
                return "O"
            case Cell_Status.HIT:
                return "X"
            case Cell_Status.ACORAZADO:
                return "A"
            case Cell_Status.SUBMARINO:
                return "S"
            case Cell_Status.DESTRUCTOR:
                return "D"
            case _:
                return "~"

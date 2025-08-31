from status import Cell_Status
class Board_Cell:

    @property
    def position_x(self) -> int:
        """The position_x property."""
        return self._position_x
    @position_x.setter
    def position_x(self, value):
        self._position_x = value

    @property
    def position_y(self) -> int:
        """The position_y property."""
        return self._position_y
    @position_y.setter
    def position_y(self, value):
        self._position_y = value

    @property
    def status(self):
        """The status property."""
        return self._status
    @status.setter
    def status(self, value):
        self._status = value

    def __init__(self, position_x: int, position_y: int, status: Cell_Status = Cell_Status.EMPTY):
        self._position_x = position_x
        self._position_y = position_y
        self._status = status
        
    def __str__(self) -> str:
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
            
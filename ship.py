# ship.py
from status import Ship_Status, Ship_Type, Ship_Orientation

class Ship:
    """
    Clase que representa un barco en el juego.
    Almacena el tipo, orientación, estado, dueño y las celdas que ocupa.
    """
        
    @property
    def ship_type(self):
        """Propiedad para obtener el tipo de barco."""
        return self._ship_type
    @ship_type.setter
    def ship_type(self, value):
        """Propiedad para establecer el tipo de barco."""
        self._ship_type = value

    @property
    def orientation(self):
        """Propiedad para obtener la orientación del barco."""
        return self._orientation
    @orientation.setter
    def orientation(self, value):
        """Propiedad para establecer la orientación del barco."""
        self._orientation = value

    @property
    def status(self):
        """Propiedad para obtener el estado del barco."""
        return self._status
    @status.setter
    def status(self, value):
        """Propiedad para establecer el estado del barco."""
        self._status = value

    @property
    def cell_list(self):
        """Propiedad para obtener la lista de celdas ocupadas por el barco."""
        return self._cell_list
    @cell_list.setter
    def cell_list(self, value):
        """Propiedad para establecer la lista de celdas ocupadas por el barco."""
        self._cell_list = value

    def __init__(self, ship_type: Ship_Type, ):
        """
        Inicializa el barco con su tipo, estado inicial, dueño y lista de celdas.
        """
        self.ship_type = ship_type
        self.status = Ship_Status.UNUSED
        self.cell_list = [self.status] * ship_type.value
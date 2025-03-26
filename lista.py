import json

class Nodo:
    """
    Representa un nodo en una lista enlazada, que puede contener cualquier tipo de dato.

    Atributos:
        dato: El valor almacenado en el nodo.
        siguiente: Referencia al siguiente nodo en la lista (None si es el último nodo).

    Métodos:
        to_dict(): Convierte el nodo a un diccionario para serialización.
        from_dict(): Método de clase para crear un nodo desde un diccionario serializado.
    """
    def __init__(self, dato):
        """
        Inicializa un nuevo nodo con el dato proporcionado.

        Args:
            dato: El valor a almacenar en el nodo.
        """
        self.dato = dato
        self.siguiente = None

    def to_dict(self):
        """
        Convierte el nodo a un formato de diccionario para serialización.

        Returns:
            dict: Un diccionario que representa el nodo, incluyendo su dato y referencia al siguiente nodo.
        """
        return {
            'dato': self.dato.to_dict() if hasattr(self.dato, 'to_dict') else self.dato,
            'siguiente': self.siguiente.to_dict() if self.siguiente else None
        }

    @classmethod
    def from_dict(cls, data):
        """
        Método de clase para reconstruir un nodo desde un diccionario serializado.

        Args:
            data (dict): Diccionario que contiene la información del nodo.

        Returns:
            Nodo: Un nuevo nodo reconstruido a partir del diccionario.
        """
        nodo = cls(data['dato'])
        nodo.siguiente = cls.from_dict(data['siguiente']) if data['siguiente'] else None
        return nodo

class Lista_Repositorios:
    """
    Implementa una lista enlazada personalizada para manejar una colección de repositorios.

    Atributos:
        tamano (int): Número de elementos en la lista.
        cabeza (Nodo): Primer nodo de la lista.

    Métodos:
        agregar(dato): Añade un nuevo repositorio a la lista.
        eliminar(dato): Elimina un repositorio de la lista por su nombre.
        obtener(valor): Recupera un repositorio por su nombre.
        to_dict(): Convierte la lista a un diccionario para serialización.
        from_dict(): Método de clase para reconstruir la lista desde un diccionario.
    """
    def __init__(self):
        """
        Inicializa una nueva lista de repositorios vacía.
        """
        self.tamano = 0
        self.cabeza = None

    def agregar(self, dato):
        """
        Agrega un nuevo repositorio a la lista.

        Args:
            dato: El repositorio a añadir.

        Raises:
            ValueError: Si el repositorio ya existe en la lista.
        """
        nodo = Nodo(dato)

        if self.tamano == 0:
            self.cabeza = nodo
            self.tamano += 1
            return

        temp = self.cabeza
        cont = 0

        if dato.nombre == temp.dato.nombre:
            raise ValueError("Repositorio previamente creado")

        while cont < self.tamano - 1:
            if dato.nombre == temp.dato.nombre:
                raise ValueError("Repositorio previamente creado")
            temp = temp.siguiente
            cont += 1

        temp.siguiente = nodo
        self.tamano += 1

    def eliminar(self, dato):
        """
        Elimina un repositorio de la lista por su nombre.

        Args:
            dato (str): Nombre del repositorio a eliminar.

        Raises:
            ValueError: Si el repositorio no existe en la lista.
        """
        temp = self.cabeza
        if dato == self.cabeza.dato.nombre:
            self.cabeza = temp.siguiente
            self.tamano -= 1
            return

        while temp is not None:
            if temp.dato.nombre == dato:
                val = temp
                val.siguiente = temp.siguiente
                self.tamano -= 1
                return
            temp = temp.siguiente

        raise ValueError("Valor inexistente")

    def obtener(self, valor):
        """
        Recupera un repositorio de la lista por su nombre.

        Args:
            valor (str): Nombre del repositorio a buscar.

        Returns:
            El repositorio encontrado.

        Raises:
            ValueError: Si el repositorio no existe en la lista.
        """
        cont = 0
        temp = self.cabeza
        while temp is not None:
            if temp.dato.nombre == valor:
                return temp.dato
            temp = temp.siguiente
            cont += 1
        raise ValueError("Valor inexistente")

    def to_dict(self):
        """
        Convierte la lista de repositorios a un diccionario para serialización.

        Returns:
            dict: Un diccionario que representa la lista de repositorios.
        """
        return {
            'tamano': self.tamano,
            'cabeza': self.cabeza.to_dict() if self.cabeza else None
        }

    @classmethod
    def from_dict(cls, data):
        """
        Método de clase para reconstruir una lista de repositorios desde un diccionario serializado.

        Args:
            data (dict): Diccionario que contiene la información de la lista.

        Returns:
            Lista_Repositorios: Una nueva lista de repositorios reconstruida.
        """
        lista = cls()
        lista.tamano = data['tamano']
        lista.cabeza = Nodo.from_dict(data['cabeza']) if data['cabeza'] else None
        return lista
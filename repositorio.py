from commit import Commit_management
from area_staging import Area_staging
from pull_request import PullRequestQueue

class Rama:
    """
    Representa una rama en un sistema de control de versiones.

    Atributos:
    - nombre (str): Nombre de la rama
    - areaStaging (Area_staging): Área de preparación de cambios
    - commitManagement (Commit_management): Gestor de commits de la rama
    """
    def __init__(self, nombre):
        """
        Inicializa una nueva rama.

        :param nombre: Nombre de la rama
        """
        self.nombre = nombre
        self.areaStaging = Area_staging()
        self.commitManagement = Commit_management()

    def nuevo_commit(self,nuevoCommit):
        self.commitManagement = nuevoCommit

    def nuevo(self,nuevoArea):
        self.areaStaging = nuevoArea

    def to_dict(self):
        """
        Convierte la rama a un diccionario para serialización.

        :return: Diccionario con los datos de la rama
        """
        return {
            'nombre': self.nombre,
            'areaStaging': self.areaStaging.to_dict(),
            'commitManagement': self.commitManagement.to_dict()
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crea una rama a partir de un diccionario serializado.

        :param data: Diccionario con los datos de la rama
        :return: Instancia de Rama
        """
        rama = cls(data['nombre'])
        rama.areaStaging = Area_staging.from_dict(data['areaStaging'])
        rama.commitManagement = Commit_management.from_dict(data['commitManagement'])
        return rama

class Repositorio:
    """
    Representa un repositorio de control de versiones.

    Atributos:
    - nombre (str): Nombre del repositorio
    - ramaActual (Rama): Rama actualmente activa
    - listaRamas (dict): Diccionario de ramas del repositorio
    - pullRequest (PullRequestQueue): Cola de Pull Requests
    """
    def __init__(self, nombre):
        """
        Inicializa un nuevo repositorio.

        :param nombre: Nombre del repositorio
        """
        self.nombre = nombre
        self.ramaActual = Rama("main")
        self.listaRamas = {"main": self.ramaActual}
        self.pullRequest = PullRequestQueue()

    def to_dict(self):
        """
        Convierte el repositorio a un diccionario para serialización.

        :return: Diccionario con los datos del repositorio
        """
        return {
            'nombre': self.nombre,
            'ramaActual': self.ramaActual.to_dict(),
            'listaRamas': {nombre: rama.to_dict() for nombre, rama in self.listaRamas.items()},
            'pullRequest': self.pullRequest.to_dict()
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crea un repositorio a partir de un diccionario serializado.

        :param data: Diccionario con los datos del repositorio
        :return: Instancia de Repositorio
        """
        repo = cls(data['nombre'])
        repo.ramaActual = Rama.from_dict(data['ramaActual'])
        repo.listaRamas = {nombre: Rama.from_dict(rama) for nombre, rama in data['listaRamas'].items()}
        repo.pullRequest = PullRequestQueue.from_dict(data['pullRequest'])
        return repo

    def branch(self, nombre_rama):
        """
        Crea una nueva rama basada en la rama actual.

        :param nombre_rama: Nombre de la nueva rama
        :raises ValueError: Si la rama ya existe
        """
        if nombre_rama in self.listaRamas:
            raise ValueError(f"La rama '{nombre_rama}' ya existe")
        
        # Crear una nueva rama copiando el estado actual
        temp = self.ramaActual.commitManagement.commit
        tempId = self.ramaActual.commitManagement.id
        tempArea = self.ramaActual.areaStaging
        self.listaRamas[nombre_rama] = Rama(nombre_rama) #Crea un objeto de tipo rama y lo añade a la lista de ramas
        self.listaRamas[nombre_rama].commitManagement.commit = temp
        self.listaRamas[nombre_rama].commitManagement.id = tempId
        self.listaRamas[nombre_rama].areaStaging = tempArea

    def checkout(self, nombre_rama):
        """
        Cambia a la rama especificada.
        
        :param nombre_rama: Nombre de la rama a la que se desea cambiar
        :return: Nombre de la rama actual después del checkout
        :raises ValueError: Si la rama no existe
        """
        if nombre_rama not in self.listaRamas:
            raise ValueError(f"La rama '{nombre_rama}' no existe")
        
        self.ramaActual = self.listaRamas[nombre_rama]
        return self.ramaActual.nombre

    def merge(self, nombre_rama):
        """
        Fusiona los cambios de la rama especificada con la rama actual.
        
        :param nombre_rama: Nombre de la rama que se desea fusionar con la actual
        :return: Mensaje de confirmación de la fusión
        :raises ValueError: Si la rama no existe o si se intenta fusionar consigo misma
        """
        
        if nombre_rama not in self.listaRamas:
            raise ValueError(f"La rama '{nombre_rama}' no existe")
        
        if nombre_rama == self.ramaActual.nombre:
            raise ValueError("No se puede fusionar una rama consigo misma")
        
        # Obtener la rama a fusionar
        rama_a_fusionar = self.listaRamas[nombre_rama]
        
        # Fusionar los commits (implementación simplificada)
        self.ramaActual.nuevo_commit(rama_a_fusionar.commitManagement)
        
        # Fusionar el staging area (implementación simplificada)
        self.ramaActual.nuevo(rama_a_fusionar.areaStaging)
        
        return f"Fusión completada: cambios de '{nombre_rama}' incorporados en '{self.ramaActual.nombre}'"
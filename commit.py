from datetime import datetime
from area_staging import Archivo

class Commit:
    """
    Representa un commit en un sistema de control de versiones.

    Atributos:
    - id (int): Identificador único del commit
    - archivos (list): Lista de archivos incluidos en el commit
    - mensaje (str): Mensaje descriptivo del commit
    - commitAnterior (Commit): Referencia al commit anterior en la cadena
    - tiempo (datetime): Marca de tiempo de creación del commit
    """
    def __init__(self,mensaje,archivos,id,commitAnterior): #Constructor clase commit
        """
        Inicializa un nuevo commit.

        :param mensaje: Mensaje descriptivo del commit
        :param archivos: Lista de archivos a incluir en el commit
        :param id: Identificador único del commit
        :param commitAnterior: Referencia al commit anterior (None si es el primer commit)
        """
        self.id = id  #Genera un ID 
        self.archivos = archivos #Guarda una lista con todos los archivos subidos en ese commit
        self.mensaje = mensaje #Guarda el mensaje dado en el commit
        self.commitAnterior = commitAnterior #Da un puntero al commit anterior, en caso ser el primer commit da None  
        self.tiempo = datetime.now()

    def to_dict(self):
        """
        Convierte el commit a un diccionario para serialización.

        :return: Diccionario con los datos del commit
        """
        return {
            'id': self.id,
            'archivos': [archivo.to_dict() for archivo in self.archivos],
            'mensaje': self.mensaje,
            'commitAnterior': self.commitAnterior.to_dict() if self.commitAnterior else None,
            'tiempo': self.tiempo.isoformat()
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crea un commit a partir de un diccionario serializado.

        :param data: Diccionario con los datos del commit
        :return: Instancia de Commit
        """
        commit = cls(
            data['mensaje'],
            [Archivo.from_dict(archivo) for archivo in data['archivos']],
            data['id'],
            Commit.from_dict(data['commitAnterior']) if data['commitAnterior'] else None
        )
        commit.tiempo = datetime.fromisoformat(data['tiempo'])
        return commit

class Commit_management:
    """
    Gestiona la creación y seguimiento de commits en un repositorio.

    Atributos:
    - commit (Commit): Último commit creado
    - id (int): Identificador para el próximo commit
    """
    def __init__(self): #constructor de la clase repositorio
        """
        Inicializa el gestor de commits.
        
        Crea un estado inicial sin commits y con ID de commit comenzando en 1.
        """
        self.commit = None
        self.id = 1

    def commit_mensaje(self,archivos,commitNombre=""):  #Metodo que genera objetos de tipo commit
        """
        Genera un nuevo commit con los archivos proporcionados.

        :param archivos: Lista de archivos a incluir en el commit
        :param commitNombre: Mensaje descriptivo del commit (opcional)
        """
        self.commit = Commit(commitNombre,archivos,self.id,self.commit)
        for arch in archivos: 
            print(f"El archivo: {arch.nombre} ha sido añadido, mensaje: {self.commit.mensaje}\n") 

        self.id += 1

    
    def log(self):
        """
        Muestra el historial de commits.

        Imprime detalles de cada commit, comenzando por el más reciente.
        
        :raises ValueError: Si no existen commits
        """
        if self.commit != None:
            print(f"Commit de ID: [{self.commit.id}]: {self.commit.mensaje}  [{self.commit.tiempo}]\n")
            for arch in self.commit.archivos: 
                print(f"Posee el archivo: {arch.nombre}\n")

            ver = self.commit.commitAnterior

            while (ver != None): 

                print(f"Commit de ID: [{ver.id}]: {ver.mensaje}   [{ver.tiempo}]\n")
                for arch in ver.archivos: 
                    print(f"Posee el archivo: {arch.nombre}\n")
                ver = ver.commitAnterior
        else:
            raise ValueError("No existen commits\n")
        
    def to_dict(self):
        """
        Convierte el gestor de commits a un diccionario para serialización.

        :return: Diccionario con los datos del gestor de commits
        """
        return {
            'commit': self.commit.to_dict() if self.commit else None,
            'id': self.id
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crea un gestor de commits a partir de un diccionario serializado.

        :param data: Diccionario con los datos del gestor de commits
        :return: Instancia de Commit_management
        """
        cm = cls()
        cm.commit = Commit.from_dict(data['commit']) if data['commit'] else None
        cm.id = data['id']
        return cm
import hashlib
from uuid import uuid4

class Archivo:
    """
    Representa un archivo en el sistema de control de versiones.

    Atributos:
    - nombre (str): Nombre del archivo
    - contenido (str): Contenido del archivo
    - estado (str): Estado actual del archivo (ej. modified, untracked, staged)
    - checksum (str): Hash SHA-1 del contenido del archivo para verificación de integridad
    """
    def __init__(self,nombreArchivo,estado,contenido=""): 
        """
        Inicializa un nuevo archivo.

        :param nombreArchivo: Nombre del archivo
        :param estado: Estado del archivo
        :param contenido: Contenido del archivo (opcional, por defecto cadena vacía)
        """
        self.nombre = nombreArchivo 
        self.contenido = contenido 
        self.estado = estado
        self.checksum = hashlib.sha1(self.contenido.encode('utf-8')).hexdigest()

    def to_dict(self):
        """
        Convierte el archivo a un diccionario para serialización.

        :return: Diccionario con los datos del archivo
        """
        return {
            'nombre': self.nombre,
            'contenido': self.contenido,
            'estado': self.estado,
            'checksum': self.checksum
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crea un archivo a partir de un diccionario serializado.

        :param data: Diccionario con los datos del archivo
        :return: Instancia de Archivo
        """
        archivo = cls(data['nombre'], data['estado'], data['contenido'])
        archivo.checksum = data['checksum']
        return archivo

class Area_staging:
    """
    Gestiona el área de staging para archivos en un sistema de control de versiones.

    Atributos:
    - archivos (list): Lista de archivos en el área de staging
    """
    def __init__(self):
        """
        Inicializa un nuevo área de staging vacía.
        """
        self.archivos = []

    def add(self,arch,estado): 
        """
        Agrega un nuevo archivo al área de staging.

        :param arch: Nombre del archivo
        :param estado: Estado del archivo
        """
        self.archivos.append(Archivo(arch,estado,str(uuid4())))

    def status(self):
        """
        Muestra el estado de los archivos en el área de staging.
        
        Imprime el nombre y estado de cada archivo.
        """
        for arch in self.archivos:
            print(f"Archivo: {arch.nombre}, estado: {arch.estado}\n")

    def remove(self):
        """
        Elimina el último archivo agregado al área de staging.
        
        :raises ValueError: Si no hay archivos en el área de staging
        """
        if len(self.archivos) != 0:
            self.archivos.pop()
            print(f"Ultimo archivo eliminado")
            return
        raise ValueError("No existen archivos")
    
    def clear(self):
        """
        Limpia completamente el área de staging, eliminando todos los archivos.
        """
        self.archivos = []
    
    def to_dict(self):
        """
        Convierte el área de staging a un diccionario para serialización.

        :return: Diccionario con los datos del área de staging
        """
        return {
            'archivos': [archivo.to_dict() for archivo in self.archivos]
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crea un área de staging a partir de un diccionario serializado.

        :param data: Diccionario con los datos del área de staging
        :return: Instancia de Area_staging
        """
        area_staging = cls()
        area_staging.archivos = [Archivo.from_dict(archivo) for archivo in data['archivos']]
        return area_staging
    
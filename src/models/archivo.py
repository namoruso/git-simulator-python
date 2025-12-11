"""
Modelo de Archivo

Representa un archivo en el sistema Git con su contenido, estado y checksum.
"""
import hashlib
from typing import Dict, Any


class Archivo:
    """
    Representa un archivo en el área de staging o en un commit.
    
    Attributes:
        nombre (str): Nombre del archivo
        contenido (str): Contenido del archivo
        estado (str): Estado del archivo (añadido/modificado/eliminado)
        checksum (str): Hash SHA-1 del contenido
    """
    
    def __init__(self, nombre_archivo: str, estado: str, contenido: str = ""):
        """
        Inicializa un nuevo archivo.
        
        Args:
            nombre_archivo: Nombre del archivo
            estado: Estado del archivo (añadido/modificado/eliminado)
            contenido: Contenido del archivo (opcional)
            
        Raises:
            ValueError: Si el estado no es válido o hay error al calcular checksum
        """
        if estado not in ["añadido", "modificado", "eliminado"]:
            raise ValueError("Estado inválido. Use: añadido/modificado/eliminado")
            
        self.nombre = nombre_archivo
        self.contenido = contenido
        self.estado = estado
        
        try:
            self.checksum = hashlib.sha1(self.contenido.encode('utf-8')).hexdigest()
        except Exception as e:
            raise ValueError(f"Error al calcular checksum: {e}")
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Serializa el archivo a diccionario.
        
        Returns:
            Diccionario con los datos del archivo
        """
        return {
            'nombre': self.nombre,
            'contenido': self.contenido,
            'estado': self.estado,
            'checksum': self.checksum
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Archivo':
        """
        Reconstruye un archivo desde un diccionario.
        
        Args:
            data: Diccionario con los datos del archivo
            
        Returns:
            Instancia de Archivo
        """
        archivo = cls(data['nombre'], data['estado'], data['contenido'])
        archivo.checksum = data['checksum']
        return archivo
    
    def __repr__(self) -> str:
        return f"Archivo(nombre='{self.nombre}', estado='{self.estado}')"

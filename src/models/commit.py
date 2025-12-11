"""
Modelo de Commit

Representa un commit en el historial de Git.
"""
from datetime import datetime
from typing import List, Dict, Any, Optional


class Commit:
    """
    Representa un commit en el historial de Git.
    
    Attributes:
        id (int): Identificador único del commit
        archivos (List): Lista de archivos incluidos en el commit
        mensaje (str): Mensaje descriptivo del commit
        commitAnterior (Optional[Commit]): Referencia al commit padre
        tiempo (datetime): Timestamp de creación del commit
    """
    
    def __init__(self, mensaje: str, archivos: List, id: int, commit_anterior: Optional['Commit']):
        """
        Inicializa un nuevo commit.
        
        Args:
            mensaje: Mensaje descriptivo del commit
            archivos: Lista de archivos incluidos
            id: Identificador único
            commit_anterior: Commit padre (None para el primer commit)
        """
        self.id = id
        self.archivos = archivos
        self.mensaje = mensaje
        self.commitAnterior = commit_anterior
        self.tiempo = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Serializa el commit a diccionario.
        
        Returns:
            Diccionario con los datos del commit
        """
        return {
            'id': self.id,
            'archivos': [archivo.to_dict() for archivo in self.archivos],
            'mensaje': self.mensaje,
            'commitAnterior': self.commitAnterior.to_dict() if self.commitAnterior else None,
            'tiempo': self.tiempo.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Optional[Dict[str, Any]]) -> Optional['Commit']:
        """
        Reconstruye un commit desde un diccionario.
        
        Args:
            data: Diccionario con los datos del commit
            
        Returns:
            Instancia de Commit o None si data es None
        """
        if data is None:
            return None
        
        from src.models.archivo import Archivo
        
        commit = cls(
            data['mensaje'],
            [Archivo.from_dict(archivo) for archivo in data['archivos']],
            data['id'],
            Commit.from_dict(data['commitAnterior']) if data['commitAnterior'] else None
        )
        commit.tiempo = datetime.fromisoformat(data['tiempo'])
        return commit
    
    def __repr__(self) -> str:
        return f"Commit(id={self.id}, mensaje='{self.mensaje}', tiempo={self.tiempo})"

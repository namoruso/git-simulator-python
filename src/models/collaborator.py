"""
Modelo de Colaborador

Representa un colaborador del repositorio.
"""
from typing import Dict, Any


class Collaborator:
    """
    Representa un colaborador del repositorio.
    
    Attributes:
        name (str): Nombre del colaborador
        author (str): Autor que añadió al colaborador
        role (str): Rol del colaborador en el proyecto
    """
    
    def __init__(self, name: str, author: str, role: str):
        """
        Inicializa un nuevo colaborador.
        
        Args:
            name: Nombre del colaborador
            author: Autor que añadió al colaborador
            role: Rol del colaborador
        """
        self.name = name
        self.author = author
        self.role = role
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Serializa el colaborador a diccionario.
        
        Returns:
            Diccionario con los datos del colaborador
        """
        return {
            'name': self.name,
            'author': self.author,
            'role': self.role
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Collaborator':
        """
        Reconstruye un colaborador desde un diccionario.
        
        Args:
            data: Diccionario con los datos del colaborador
            
        Returns:
            Instancia de Collaborator
        """
        return cls(data['name'], data['author'], data['role'])
    
    def __repr__(self) -> str:
        return f"Collaborator(name='{self.name}', role='{self.role}')"

"""
Modelos de Roles y Permisos

Representa roles y permisos en el sistema.
"""
from typing import Dict, Any, List


class Permission:
    """
    Representa un permiso en el sistema.
    
    Attributes:
        name (str): Nombre del permiso
        description (str): Descripción del permiso
    """
    
    def __init__(self, name: str, description: str = ""):
        """
        Inicializa un nuevo permiso.
        
        Args:
            name: Nombre del permiso
            description: Descripción opcional del permiso
        """
        self.name = name
        self.description = description
    
    def to_dict(self) -> Dict[str, Any]:
        """Serializa el permiso a diccionario."""
        return {
            'name': self.name,
            'description': self.description
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Permission':
        """Reconstruye un permiso desde un diccionario."""
        return cls(data['name'], data.get('description', ''))
    
    def __repr__(self) -> str:
        return f"Permission(name='{self.name}')"


class Role:
    """
    Representa un rol con sus permisos asociados.
    
    Attributes:
        name (str): Nombre del rol
        permissions (List[Permission]): Lista de permisos del rol
    """
    
    def __init__(self, name: str):
        """
        Inicializa un nuevo rol.
        
        Args:
            name: Nombre del rol
        """
        self.name = name
        self.permissions: List[Permission] = []
    
    def add_permission(self, permission: Permission) -> None:
        """
        Añade un permiso al rol.
        
        Args:
            permission: Permiso a añadir
        """
        if permission not in self.permissions:
            self.permissions.append(permission)
    
    def remove_permission(self, permission_name: str) -> None:
        """
        Elimina un permiso del rol.
        
        Args:
            permission_name: Nombre del permiso a eliminar
        """
        self.permissions = [p for p in self.permissions if p.name != permission_name]
    
    def has_permission(self, permission_name: str) -> bool:
        """
        Verifica si el rol tiene un permiso específico.
        
        Args:
            permission_name: Nombre del permiso a verificar
            
        Returns:
            True si el rol tiene el permiso, False en caso contrario
        """
        return any(p.name == permission_name for p in self.permissions)
    
    def to_dict(self) -> Dict[str, Any]:
        """Serializa el rol a diccionario."""
        return {
            'name': self.name,
            'permissions': [p.to_dict() for p in self.permissions]
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Role':
        """Reconstruye un rol desde un diccionario."""
        role = cls(data['name'])
        role.permissions = [Permission.from_dict(p) for p in data['permissions']]
        return role
    
    def __repr__(self) -> str:
        return f"Role(name='{self.name}', permissions={len(self.permissions)})"

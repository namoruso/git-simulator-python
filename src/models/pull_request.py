"""
Modelo de Pull Request

Representa una solicitud de fusión entre ramas.
"""
from datetime import datetime
from typing import Dict, Any, List, Optional


class PullRequest:
    """
    Representa un Pull Request en el sistema Git.
    
    Attributes:
        id (int): Identificador único del PR
        title (str): Título del PR
        description (str): Descripción detallada
        author (str): Autor del PR
        source_branch (str): Rama origen
        target_branch (str): Rama destino
        created_at (datetime): Fecha de creación
        status (str): Estado actual del PR
        comments (str): Comentarios de revisión
        merged_at (Optional[datetime]): Fecha de fusión
        tags (List[str]): Etiquetas asociadas
    """
    
    def __init__(self, pr_id: int, title: str, description: str, author: str, 
                 source_branch: str, target_branch: str):
        """
        Inicializa un nuevo Pull Request.
        
        Args:
            pr_id: Identificador único
            title: Título del PR
            description: Descripción detallada
            author: Autor del PR
            source_branch: Rama origen
            target_branch: Rama destino
        """
        self.id = pr_id
        self.title = title
        self.description = description
        self.author = author
        self.source_branch = source_branch
        self.target_branch = target_branch
        self.created_at = datetime.now()
        self.status = "Pendiente"
        self.comments = ""
        self.merged_at: Optional[datetime] = None
        self.tags: List[str] = []
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Serializa el PR a diccionario.
        
        Returns:
            Diccionario con los datos del PR
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'author': self.author,
            'source_branch': self.source_branch,
            'target_branch': self.target_branch,
            'created_at': self.created_at.isoformat(),
            'status': self.status,
            'comments': self.comments,
            'merged_at': self.merged_at.isoformat() if self.merged_at else None,
            'tags': self.tags
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PullRequest':
        """
        Reconstruye un PR desde un diccionario.
        
        Args:
            data: Diccionario con los datos del PR
            
        Returns:
            Instancia de PullRequest
        """
        pr = cls(
            data['id'],
            data['title'],
            data['description'],
            data['author'],
            data['source_branch'],
            data['target_branch']
        )
        pr.status = data['status']
        pr.comments = data['comments']
        pr.tags = data['tags']
        pr.created_at = datetime.fromisoformat(data['created_at'])
        pr.merged_at = datetime.fromisoformat(data['merged_at']) if data['merged_at'] else None
        return pr
    
    def review(self, comment: str) -> None:
        """Añade un comentario de revisión al PR."""
        self.comments = comment
        self.status = "En revisión"
    
    def approve(self) -> None:
        """Aprueba el PR."""
        self.status = "Aprobado"
    
    def reject(self) -> None:
        """Rechaza el PR."""
        self.status = "Rechazado"
    
    def merge(self) -> None:
        """Fusiona el PR."""
        self.status = "Fusionado"
        self.merged_at = datetime.now()
    
    def add_tag(self, tag: str) -> None:
        """Añade una etiqueta al PR."""
        if tag not in self.tags:
            self.tags.append(tag)
    
    def __repr__(self) -> str:
        return f"PullRequest(id={self.id}, {self.source_branch}→{self.target_branch}, status='{self.status}')"

"""
Implementación de Cola (Queue) para Pull Requests

Complejidad temporal:
- Enqueue (encolar): O(1)
- Dequeue (desencolar): O(n) - debido a pop(0) en lista de Python
- Front (frente): O(1)
"""
from typing import List, Dict, Any, Optional
import string
from random import choice
from src.models.pull_request import PullRequest


class ColaPullRequests:
    """
    Implementación de cola (FIFO - First In First Out) para Pull Requests.
    
    Esta estructura permite gestionar PRs en orden de llegada,
    donde el primer PR creado es el primero en ser procesado.
    
    Attributes:
        cola (List[PullRequest]): Lista que almacena los PRs
        next_id (int): Próximo ID a asignar
    """
    
    def __init__(self):
        """Inicializa una cola vacía."""
        self.cola: List[PullRequest] = []
        self.next_id = 1
    
    def encolar(self, pr: PullRequest) -> None:
        """
        Añade un PR al final de la cola.
        
        Args:
            pr: Pull Request a encolar
            
        Complejidad: O(1)
        """
        self.cola.append(pr)
    
    def desencolar(self) -> PullRequest:
        """
        Remueve y retorna el PR del frente de la cola.
        
        Returns:
            El PR removido
            
        Raises:
            ValueError: Si la cola está vacía
            
        Complejidad: O(n) - debido a pop(0)
        """
        if self.esta_vacia():
            raise ValueError("Cola vacía")
        return self.cola.pop(0)
    
    def esta_vacia(self) -> bool:
        """
        Verifica si la cola está vacía.
        
        Returns:
            True si la cola está vacía, False en caso contrario
            
        Complejidad: O(1)
        """
        return len(self.cola) == 0
    
    def frente(self) -> Optional[PullRequest]:
        """
        Retorna el PR del frente sin removerlo.
        
        Returns:
            El PR en el frente o None si está vacía
            
        Complejidad: O(1)
        """
        if self.esta_vacia():
            return None
        return self.cola[0]
    
    def tamano(self) -> int:
        """
        Retorna el número de PRs en la cola.
        
        Returns:
            Cantidad de PRs
            
        Complejidad: O(1)
        """
        return len(self.cola)
    
    def generar_id(self) -> int:
        """Genera el próximo ID disponible."""
        return self.next_id
    
    def crear_pr(self, source_branch: str, target_branch: str) -> PullRequest:
        """
        Crea un nuevo Pull Request y lo encola.
        
        Args:
            source_branch: Rama origen
            target_branch: Rama destino
            
        Returns:
            El PR creado
            
        Raises:
            ValueError: Si las ramas son inválidas
        """
        if not source_branch or not target_branch:
            raise ValueError("Las ramas origen y destino son requeridas")
        if source_branch == target_branch:
            raise ValueError("No se puede crear PR entre la misma rama")
        
        pr = PullRequest(
            self.next_id,
            self._generar_cadena_aleatoria(8),
            self._generar_cadena_aleatoria(50),
            self._generar_cadena_aleatoria(10),
            source_branch,
            target_branch
        )
        self.next_id += 1
        self.encolar(pr)
        return pr
    
    def _generar_cadena_aleatoria(self, n: int) -> str:
        """Genera una cadena aleatoria de longitud n."""
        return "".join(choice(string.ascii_letters) for _ in range(n))
    
    def buscar_por_id(self, pr_id: int) -> PullRequest:
        """
        Busca un PR por su ID.
        
        Args:
            pr_id: ID del PR a buscar
            
        Returns:
            El PR encontrado
            
        Raises:
            ValueError: Si el PR no existe
            
        Complejidad: O(n)
        """
        for pr in self.cola:
            if str(pr.id) == str(pr_id):
                return pr
        raise ValueError(f"PR #{pr_id} no encontrado")
    
    def listar_prs(self) -> List[Dict[str, Any]]:
        """
        Lista todos los PRs con información básica.
        
        Returns:
            Lista de diccionarios con info de cada PR
            
        Complejidad: O(n)
        """
        return [{
            "id": pr.id,
            "title": pr.title,
            "status": pr.status,
            "source": pr.source_branch,
            "target": pr.target_branch
        } for pr in self.cola]
    
    def limpiar_cola(self) -> None:
        """Vacía completamente la cola."""
        self.cola = []
    
    def to_dict(self) -> Dict[str, Any]:
        """Serializa la cola a diccionario."""
        return {
            'cola': [pr.to_dict() for pr in self.cola],
            'next_id': self.next_id
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ColaPullRequests':
        """Reconstruye la cola desde un diccionario."""
        cola = cls()
        cola.cola = [PullRequest.from_dict(pr) for pr in data['cola']]
        cola.next_id = data['next_id']
        return cola
    
    def __len__(self) -> int:
        """Permite usar len() en la cola."""
        return self.tamano()
    
    def __repr__(self) -> str:
        return f"ColaPullRequests(size={self.tamano()})"

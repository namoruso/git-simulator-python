"""
Implementación de Pila (Stack) para el área de staging

Complejidad temporal:
- Push (apilar): O(1)
- Pop (desapilar): O(1)
- Peek (ver_tope): O(1)
"""
from typing import List, Dict, Any, Optional
from uuid import uuid4
from src.models.archivo import Archivo


class PilaStaging:
    """
    Implementación de pila (LIFO - Last In First Out) para el área de staging.
    
    Esta estructura permite añadir y remover archivos del staging area,
    donde el último archivo añadido es el primero en ser removido.
    
    Attributes:
        pila (List[Archivo]): Lista que almacena los archivos
        tope (int): Índice del elemento en el tope de la pila
    """
    
    def __init__(self):
        """Inicializa una pila vacía."""
        self.pila: List[Archivo] = []
        self.tope = -1
    
    def apilar(self, archivo: str, estado: str) -> Archivo:
        """
        Añade un archivo al tope de la pila.
        
        Args:
            archivo: Nombre del archivo
            estado: Estado del archivo (añadido/modificado/eliminado)
            
        Returns:
            El archivo creado y apilado
            
        Raises:
            ValueError: Si el nombre está vacío o el estado es inválido
            
        Complejidad: O(1)
        """
        if not archivo:
            raise ValueError("El nombre del archivo no puede estar vacío")
        if estado not in ["añadido", "modificado", "eliminado"]:
            raise ValueError("Estado inválido. Use: añadido/modificado/eliminado")
        
        nuevo_archivo = Archivo(archivo, estado, str(uuid4()))
        self.pila.append(nuevo_archivo)
        self.tope += 1
        return nuevo_archivo
    
    def desapilar(self) -> Archivo:
        """
        Remueve y retorna el archivo del tope de la pila.
        
        Returns:
            El archivo removido
            
        Raises:
            ValueError: Si la pila está vacía
            
        Complejidad: O(1)
        """
        if self.esta_vacia():
            raise ValueError("Pila vacía")
        self.tope -= 1
        return self.pila.pop()
    
    def esta_vacia(self) -> bool:
        """
        Verifica si la pila está vacía.
        
        Returns:
            True si la pila está vacía, False en caso contrario
            
        Complejidad: O(1)
        """
        return self.tope == -1
    
    def ver_tope(self) -> Optional[Archivo]:
        """
        Retorna el archivo del tope sin removerlo.
        
        Returns:
            El archivo en el tope o None si está vacía
            
        Complejidad: O(1)
        """
        if self.esta_vacia():
            return None
        return self.pila[self.tope]
    
    def limpiar(self) -> None:
        """
        Vacía completamente la pila.
        
        Complejidad: O(1)
        """
        self.pila = []
        self.tope = -1
    
    def tamano(self) -> int:
        """
        Retorna el número de elementos en la pila.
        
        Returns:
            Cantidad de archivos en la pila
            
        Complejidad: O(1)
        """
        return self.tope + 1
    
    def listar_archivos(self) -> List[Archivo]:
        """
        Retorna la lista de archivos en orden inverso (LIFO).
        
        Returns:
            Lista de archivos del más reciente al más antiguo
            
        Complejidad: O(n)
        """
        return [archivo for archivo in reversed(self.pila)]
    
    def to_dict(self) -> Dict[str, Any]:
        """Serializa la pila a diccionario."""
        return {
            'archivos': [archivo.to_dict() for archivo in self.pila],
            'tope': self.tope
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PilaStaging':
        """Reconstruye la pila desde un diccionario."""
        pila = cls()
        pila.pila = [Archivo.from_dict(archivo) for archivo in data['archivos']]
        pila.tope = data['tope']
        return pila
    
    def __len__(self) -> int:
        """Permite usar len() en la pila."""
        return self.tamano()
    
    def __repr__(self) -> str:
        return f"PilaStaging(size={self.tamano()})"

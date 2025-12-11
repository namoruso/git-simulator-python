"""
Implementación de Lista Enlazada (Linked List)

Complejidad temporal:
- Insertar al final: O(1)
- Buscar: O(n)
- Eliminar: O(n)
- Iterar: O(n)
"""
from typing import Any, Dict, Optional, Iterator


class Nodo:
    """
    Nodo para lista enlazada.
    
    Attributes:
        dato: Dato almacenado en el nodo
        siguiente: Referencia al siguiente nodo
    """
    
    def __init__(self, dato: Any):
        """
        Inicializa un nuevo nodo.
        
        Args:
            dato: Dato a almacenar
        """
        self.dato = dato
        self.siguiente: Optional['Nodo'] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Serializa el nodo a diccionario."""
        return {
            'dato': self.dato.to_dict() if hasattr(self.dato, 'to_dict') else self.dato,
            'siguiente': self.siguiente.to_dict() if self.siguiente else None
        }
    
    @classmethod
    def from_dict(cls, data: Optional[Dict[str, Any]]) -> Optional['Nodo']:
        """Reconstruye un nodo desde un diccionario."""
        if data is None:
            return None
        nodo = cls(data['dato'])
        nodo.siguiente = cls.from_dict(data['siguiente'])
        return nodo


class ListaEnlazada:
    """
    Implementación completa de lista enlazada simple con iterador.
    
    Attributes:
        cabeza: Primer nodo de la lista
        cola: Último nodo de la lista
        tamano: Número de elementos en la lista
    """
    
    def __init__(self):
        """Inicializa una lista vacía."""
        self.cabeza: Optional[Nodo] = None
        self.cola: Optional[Nodo] = None
        self.tamano = 0
    
    def esta_vacia(self) -> bool:
        """
        Verifica si la lista está vacía.
        
        Returns:
            True si está vacía, False en caso contrario
            
        Complejidad: O(1)
        """
        return self.tamano == 0
    
    def agregar_al_final(self, dato: Any) -> None:
        """
        Añade un elemento al final de la lista.
        
        Args:
            dato: Dato a añadir
            
        Complejidad: O(1)
        """
        nuevo_nodo = Nodo(dato)
        if self.esta_vacia():
            self.cabeza = nuevo_nodo
        else:
            self.cola.siguiente = nuevo_nodo
        self.cola = nuevo_nodo
        self.tamano += 1
    
    def eliminar_por_valor(self, valor: Any) -> Any:
        """
        Elimina el primer nodo que contenga el valor especificado.
        
        Args:
            valor: Valor a buscar y eliminar
            
        Returns:
            El dato del nodo eliminado
            
        Raises:
            ValueError: Si la lista está vacía o el valor no se encuentra
            
        Complejidad: O(n)
        """
        if self.esta_vacia():
            raise ValueError("Lista vacía")
        
        actual = self.cabeza
        anterior = None
        
        while actual is not None:
            if actual.dato == valor or (hasattr(actual.dato, 'nombre') and actual.dato.nombre == valor):
                if anterior is None:
                    self.cabeza = actual.siguiente
                    if self.cabeza is None:
                        self.cola = None
                else:
                    anterior.siguiente = actual.siguiente
                    if actual.siguiente is None:
                        self.cola = anterior
                self.tamano -= 1
                return actual.dato
            anterior = actual
            actual = actual.siguiente
        
        raise ValueError("Valor no encontrado")
    
    def buscar(self, valor: Any) -> Any:
        """
        Busca un elemento en la lista.
        
        Args:
            valor: Valor a buscar
            
        Returns:
            El dato encontrado
            
        Raises:
            ValueError: Si el valor no se encuentra
            
        Complejidad: O(n)
        """
        actual = self.cabeza
        while actual is not None:
            if actual.dato == valor or (hasattr(actual.dato, 'nombre') and actual.dato.nombre == valor):
                return actual.dato
            actual = actual.siguiente
        raise ValueError("Valor no encontrado")
    
    def __iter__(self) -> Iterator[Any]:
        """
        Permite iterar sobre la lista.
        
        Yields:
            Cada dato en la lista
            
        Complejidad: O(n)
        """
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente
    
    def to_dict(self) -> Dict[str, Any]:
        """Serializa la lista a diccionario."""
        return {
            'tamano': self.tamano,
            'cabeza': self.cabeza.to_dict() if self.cabeza else None
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ListaEnlazada':
        """Reconstruye la lista desde un diccionario."""
        lista = cls()
        lista.tamano = data['tamano']
        lista.cabeza = Nodo.from_dict(data['cabeza'])
        
        actual = lista.cabeza
        while actual and actual.siguiente:
            actual = actual.siguiente
        lista.cola = actual
        
        return lista
    
    def __len__(self) -> int:
        """Permite usar len() en la lista."""
        return self.tamano
    
    def __repr__(self) -> str:
        return f"ListaEnlazada(size={self.tamano})"


class ListaRepositorios(ListaEnlazada):
    """
    Lista enlazada especializada para repositorios.
    
    Extiende ListaEnlazada con métodos específicos para gestión de repositorios.
    """
    
    def agregar_repositorio(self, repositorio: Any) -> None:
        """
        Añade un repositorio a la lista.
        
        Args:
            repositorio: Repositorio a añadir
            
        Raises:
            ValueError: Si el repositorio ya existe
        """
        try:
            self.buscar(repositorio.nombre)
            raise ValueError(f"Repositorio '{repositorio.nombre}' ya existe")
        except ValueError as e:
            if "no encontrado" not in str(e).lower():
                raise
            self.agregar_al_final(repositorio)
    
    def obtener_repositorio(self, nombre: str) -> Any:
        """
        Obtiene un repositorio por nombre.
        
        Args:
            nombre: Nombre del repositorio
            
        Returns:
            El repositorio encontrado
            
        Raises:
            ValueError: Si el repositorio no existe
        """
        return self.buscar(nombre)
    
    def eliminar_repositorio(self, nombre: str) -> Any:
        """
        Elimina un repositorio por nombre.
        
        Args:
            nombre: Nombre del repositorio
            
        Returns:
            El repositorio eliminado
            
        Raises:
            ValueError: Si el repositorio no existe
        """
        return self.eliminar_por_valor(nombre)

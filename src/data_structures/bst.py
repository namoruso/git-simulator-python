"""
Árbol Binario de Búsqueda (BST) para Colaboradores
"""
from typing import Optional
from src.models.collaborator import Collaborator


class BSTCollaboratorNode:
    """Nodo para el árbol binario de búsqueda de colaboradores"""
    def __init__(self, collaborator: Collaborator):
        self.collaborator = collaborator
        self.left = None
        self.right = None

    def to_dict(self):
        return {
            'collaborator': self.collaborator.to_dict(),
            'left': self.left.to_dict() if self.left else None,
            'right': self.right.to_dict() if self.right else None
        }

    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        
        node = cls(Collaborator.from_dict(data['collaborator']))
        node.left = cls.from_dict(data['left'])
        node.right = cls.from_dict(data['right'])
        return node

class CollaboratorsBST:
    """Árbol binario de búsqueda para colaboradores"""
    def __init__(self):
        self.root = None

    def add(self, collaborator: Collaborator):
        """Añade un colaborador al árbol"""
        if not self.root:
            self.root = BSTCollaboratorNode(collaborator)
        else:
            self._add_recursive(self.root, collaborator)

    def _add_recursive(self, node: BSTCollaboratorNode, collaborator: Collaborator):
        """Método auxiliar recursivo para añadir"""
        if collaborator.name.lower() < node.collaborator.name.lower():
            if node.left:
                self._add_recursive(node.left, collaborator)
            else:
                node.left = BSTCollaboratorNode(collaborator)
        else:
            if node.right:
                self._add_recursive(node.right, collaborator)
            else:
                node.right = BSTCollaboratorNode(collaborator)

    def remove(self, name: str):
        """Elimina un colaborador por nombre"""
        self.root = self._remove_recursive(self.root, name.lower())

    def _remove_recursive(self, node: BSTCollaboratorNode, name: str):
        """Método auxiliar recursivo para eliminar"""
        if not node:
            return None
        
        if name < node.collaborator.name.lower():
            node.left = self._remove_recursive(node.left, name)
        elif name > node.collaborator.name.lower():
            node.right = self._remove_recursive(node.right, name)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            
            min_node = self._find_min(node.right)
            node.collaborator = min_node.collaborator
            node.right = self._remove_recursive(node.right, min_node.collaborator.name.lower())
        
        return node

    def _find_min(self, node: BSTCollaboratorNode):
        """Encuentra el nodo mínimo"""
        while node.left:
            node = node.left
        return node

    def find(self, name: str) -> Optional[Collaborator]:
        """Busca un colaborador por nombre"""
        node = self._find_recursive(self.root, name.lower())
        return node.collaborator if node else None

    def _find_recursive(self, node: BSTCollaboratorNode, name: str):
        """Método auxiliar recursivo para búsqueda"""
        if not node:
            return None
        
        if name == node.collaborator.name.lower():
            return node
        elif name < node.collaborator.name.lower():
            return self._find_recursive(node.left, name)
        else:
            return self._find_recursive(node.right, name)

    def list_preorder(self):
        """Lista colaboradores en preorden"""
        return self._preorder_recursive(self.root, [])

    def _preorder_recursive(self, node: BSTCollaboratorNode, result: list):
        """Recorrido preorden recursivo"""
        if node:
            result.append(node.collaborator)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
        return result

    def list_inorder(self):
        """Lista colaboradores en inorden (orden alfabético)"""
        return self._inorder_recursive(self.root, [])

    def _inorder_recursive(self, node: BSTCollaboratorNode, result: list):
        """Recorrido inorden recursivo"""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.collaborator)
            self._inorder_recursive(node.right, result)
        return result

    def to_dict(self):
        """Serializa el árbol a diccionario"""
        return {
            'root': self.root.to_dict() if self.root else None
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye el árbol desde diccionario"""
        tree = cls()
        tree.root = BSTCollaboratorNode.from_dict(data['root'])
        return tree
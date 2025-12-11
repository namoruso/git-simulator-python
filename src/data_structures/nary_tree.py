"""
Árbol N-ario para Gestión de Ramas Git
"""
import json
from typing import List, Dict, Optional

from src.data_structures.stack import PilaStaging
from src.core.commit_management import CommitManagement


class NaryTreeNode:
    """Nodo para árbol n-ario que representa una rama git"""
    def __init__(self, name: str):
        self.name = name
        self.children: List[NaryTreeNode] = []
        self.commits = CommitManagement()
        self.parent: Optional[NaryTreeNode] = None
        self.areaStaging = PilaStaging()
        self.commitManagement = CommitManagement()

    def add_child(self, child_node):
        """Añade una rama hija"""
        child_node.parent = self
        self.children.append(child_node)

    def find_child(self, branch_name: str):
        """Busca una rama hija por nombre"""
        for child in self.children:
            if child.name == branch_name:
                return child
        return None

    def to_dict(self):
        """Serializa el nodo a diccionario"""
        return {
            'name': self.name,
            'children': [child.to_dict() for child in self.children],
            'commits': self.commits.to_dict(),
            'parent': self.parent.name if self.parent else None
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye el nodo desde diccionario"""
        node = cls(data['name'])
        node.commits = CommitManagement.from_dict(data['commits'])
        node.children = [cls.from_dict(child) for child in data['children']]
        for child in node.children:
            child.parent = node
        return node

class BranchTree:
    """Árbol n-ario para gestión de ramas git"""
    def __init__(self):
        self.root = NaryTreeNode("main")
        self.current_branch = self.root

    def create_branch(self, branch_name: str):
        """Crea una nueva rama bajo la actual"""
        if self.current_branch.find_child(branch_name):
            raise ValueError(f"La rama '{branch_name}' ya existe")
        
        new_branch = NaryTreeNode(branch_name)
        
        for archivo in self.current_branch.areaStaging.listar_archivos():
            new_branch.areaStaging.apilar(archivo.nombre, archivo.estado)
            
        self.current_branch.add_child(new_branch)
        return new_branch

    def delete_branch(self, branch_name: str):
        """Elimina una rama si ha sido fusionada"""
        branch_to_delete = self.find_branch(branch_name)
        if not branch_to_delete:
            raise ValueError(f"Rama '{branch_name}' no encontrada")
        
        if branch_to_delete.children:
            raise ValueError(f"No se puede eliminar '{branch_name}': tiene ramas hijas")
        
        parent = branch_to_delete.parent
        if parent:
            parent.children.remove(branch_to_delete)
        else:
            raise ValueError("No se puede eliminar la rama main")

    def find_branch(self, branch_name: str, start_node=None):
        """Busca una rama en el árbol"""
        if start_node is None:
            start_node = self.root
        
        if start_node.name == branch_name:
            return start_node
        
        for child in start_node.children:
            found = self.find_branch(branch_name, child)
            if found:
                return found
        
        return None

    def checkout(self, branch_name: str):
        """Cambia a la rama especificada"""
        branch = self.find_branch(branch_name)
        if not branch:
            raise ValueError(f"Rama '{branch_name}' no encontrada")
        
        self.current_branch = branch
        return branch

    def merge(self, source_branch_name: str, target_branch_name: str):
        """Fusiona una rama en otra"""
        source = self.find_branch(source_branch_name)
        target = self.find_branch(target_branch_name)
        
        if not source or not target:
            raise ValueError("Una o ambas ramas no existen")
        
        last_source_commit = source.commits.lista_commits.ultimo.commit if source.commits.lista_commits.ultimo else None
        if last_source_commit:
            target.commits.lista_commits.agregar_commit(
                f"Merge from {source_branch_name}",
                last_source_commit.archivos
            )
        
        return f"Merge completado de {source_branch_name} a {target_branch_name}"

    def list_branches_preorder(self, node=None, level=0):
        """Lista ramas en preorden con indentación"""
        if node is None:
            node = self.root
        
        branches = []
        branches.append("  " * level + node.name)
        
        for child in node.children:
            branches.extend(self.list_branches_preorder(child, level + 1))
        
        return branches

    def to_dict(self):
        """Serializa el árbol completo"""
        return {
            'root': self.root.to_dict(),
            'current_branch': self.current_branch.name
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye el árbol desde diccionario"""
        tree = cls()
        tree.root = NaryTreeNode.from_dict(data['root'])
        tree.current_branch = tree.find_branch(data['current_branch'])
        return tree
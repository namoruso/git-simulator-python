"""
Gestión de Repositorios
"""
from src.models.collaborator import Collaborator
from src.data_structures.bst import CollaboratorsBST
from src.core.commit_management import CommitManagement
from src.data_structures.stack import PilaStaging
from src.data_structures.btree import GitBTree
from src.data_structures.nary_tree import BranchTree
from src.data_structures.avl import RolesAVL
from src.models.role import Permission, Role
from src.data_structures.queue import ColaPullRequests


class Rama:
    """
    Clase Rama adaptada para usar las nuevas estructuras
    """
    def __init__(self, nombre):
        self.nombre = nombre
        self.areaStaging = PilaStaging()
        self.commitManagement = CommitManagement()

    def to_dict(self):
        return {
            'nombre': self.nombre,
            'areaStaging': self.areaStaging.to_dict(),
            'commitManagement': self.commitManagement.to_dict()
        }

    @classmethod
    def from_dict(cls, data):
        rama = cls(data['nombre'])
        rama.areaStaging = PilaStaging.from_dict(data['areaStaging'])
        rama.commitManagement = CommitManagement.from_dict(data['commitManagement'])
        return rama

class Repositorio:
    def __init__(self, nombre):
        self.nombre = nombre
        self.branch_tree = BranchTree()  
        self.collaborators_bst = CollaboratorsBST()
        self.file_btree = GitBTree()
        self.roles_avl = RolesAVL()
        self.pullRequest = ColaPullRequests()

    @property
    def ramaActual(self):
        """Propiedad para compatibilidad con código existente"""
        return self.branch_tree.current_branch

    def branch(self, nombre_rama):
        """Crea una nueva rama"""
        return self.branch_tree.create_branch(nombre_rama)

    def checkout(self, nombre_rama):
        """Cambia de rama"""
        return self.branch_tree.checkout(nombre_rama)

    def merge(self, source_branch):
        """Fusiona ramas"""
        target_branch = self.branch_tree.current_branch.name
        return self.branch_tree.merge(source_branch, target_branch)

    def add_collaborator(self, name, author, role):
        """Añade un colaborador al BST"""
        self.collaborators_bst.add(Collaborator(name, author, role))

    def agregar_colaborador(self, nombre: str, rol: str):
        """Valida y añade colaborador al BST"""
        if not nombre or not rol:
            raise ValueError("Nombre y rol son requeridos")
            
        if len(nombre) > 50:
            raise ValueError("Nombre demasiado largo (máx 50 caracteres)")
            
        if self._buscar_colaborador(nombre):
            raise ValueError(f"El colaborador '{nombre}' ya existe")
            
        nuevo = Collaborator(nombre, "system", rol)  
        self.collaborators_bst.add(nuevo)
        
    def _buscar_colaborador(self, nombre: str):
        """Búsqueda segura en el BST"""
        try:
            return self.collaborators_bst.find(nombre)
        except ValueError:
            return None

    def add_file_to_btree(self, file_hash, file_obj):
        """Añade un archivo al B-Tree"""
        self.file_btree.insert(file_hash, file_obj)

    def add_user_role(self, email, role_name, permissions):
        """Añade un usuario con rol al AVL"""
        role = Role(role_name)
        for perm in permissions:
            role.add_permission(Permission(perm))
        self.roles_avl.add_user(email, role)

    def to_dict(self):
        """Serialización actualizada"""
        return {
            'nombre': self.nombre,
            'branch_tree': self.branch_tree.to_dict(),
            'collaborators_bst': self.collaborators_bst.to_dict(),
            'file_btree': self.file_btree.to_dict(),
            'roles_avl': self.roles_avl.to_dict(),
            'pullRequest': self.pullRequest.to_dict()
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstrucción desde diccionario"""
        repo = cls(data['nombre'])
        repo.branch_tree = BranchTree.from_dict(data['branch_tree'])
        repo.collaborators_bst = CollaboratorsBST.from_dict(data['collaborators_bst'])
        repo.file_btree = GitBTree.from_dict(data['file_btree'])
        repo.roles_avl = RolesAVL.from_dict(data['roles_avl'])
        repo.pullRequest = ColaPullRequests.from_dict(data['pullRequest'])
        return repo
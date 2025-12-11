"""
Árbol AVL para Roles y Permisos
"""
from typing import Optional
from src.models.role import Permission, Role



class AVLUserNode:
    """Nodo para el árbol AVL que representa un usuario"""
    def __init__(self, email: str, role: Role = None):
        self.email = email
        self.role = role if role else Role("guest")
        self.left = None
        self.right = None
        self.height = 1

    def to_dict(self):
        return {
            'email': self.email,
            'role': self.role.to_dict(),
            'left': self.left.to_dict() if self.left else None,
            'right': self.right.to_dict() if self.right else None,
            'height': self.height
        }

    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        
        node = cls(data['email'], Role.from_dict(data['role']))
        node.left = cls.from_dict(data['left'])
        node.right = cls.from_dict(data['right'])
        node.height = data['height']
        return node

class RolesAVL:
    """Árbol AVL para gestión de roles y permisos"""
    def __init__(self):
        self.root = None

    def _get_height(self, node):
        if not node:
            return 0
        return node.height

    def _get_balance(self, node):
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _rotate_right(self, y):
        x = y.left
        T2 = x.right
        
        x.right = y
        y.left = T2
        
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        x.height = 1 + max(self._get_height(x.left), self._get_height(x.right))
        
        return x

    def _rotate_left(self, x):
        y = x.right
        T2 = y.left
        
        y.left = x
        x.right = T2
        
        x.height = 1 + max(self._get_height(x.left), self._get_height(x.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        
        return y

    def add_user(self, email: str, role: Role = None):
        """Añade un usuario con su rol al árbol"""
        self.root = self._insert(self.root, email, role)

    def _insert(self, node, email, role):
        if not node:
            return AVLUserNode(email, role)
        
        if email < node.email:
            node.left = self._insert(node.left, email, role)
        else:
            node.right = self._insert(node.right, email, role)
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        
        balance = self._get_balance(node)
        

        if balance > 1 and email < node.left.email:
            return self._rotate_right(node)
        
        if balance < -1 and email > node.right.email:
            return self._rotate_left(node)
        
        if balance > 1 and email > node.left.email:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        
        if balance < -1 and email < node.right.email:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        
        return node

    def remove_user(self, email: str):
        """Elimina un usuario del árbol"""
        self.root = self._delete(self.root, email)

    def _delete(self, node, email):
        if not node:
            return node
        
        if email < node.email:
            node.left = self._delete(node.left, email)
        elif email > node.email:
            node.right = self._delete(node.right, email)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            
            temp = self._get_min_node(node.right)
            node.email = temp.email
            node.role = temp.role
            node.right = self._delete(node.right, temp.email)
        
        if not node:
            return node
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        
        balance = self._get_balance(node)
        

        if balance > 1 and self._get_balance(node.left) >= 0:
            return self._rotate_right(node)
        
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self._rotate_left(node)
        
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        
        return node

    def _get_min_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def find_user(self, email: str) -> Optional[AVLUserNode]:
        """Busca un usuario por email"""
        return self._find(self.root, email)

    def _find(self, node, email):
        if not node:
            return None
        
        if email == node.email:
            return node
        elif email < node.email:
            return self._find(node.left, email)
        else:
            return self._find(node.right, email)

    def update_user_role(self, email: str, new_role: Role):
        """Actualiza el rol de un usuario"""
        user = self.find_user(email)
        if user:
            user.role = new_role

    def check_permission(self, email: str, permission_name: str) -> bool:
        """Verifica si un usuario tiene un permiso específico"""
        user = self.find_user(email)
        if not user:
            return False
        return user.role.has_permission(permission_name)

    def list_users_postorder(self, node=None, result=None):
        """Lista usuarios en postorden"""
        if node is None:
            node = self.root
        if result is None:
            result = []
        
        if node.left:
            self.list_users_postorder(node.left, result)
        if node.right:
            self.list_users_postorder(node.right, result)
        
        result.append({
            'email': node.email,
            'role': node.role.name,
            'permissions': [p.name for p in node.role.permissions]
        })
        
        return result

    def to_dict(self):
        """Serializa el árbol AVL a diccionario"""
        return {
            'root': self.root.to_dict() if self.root else None
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye el árbol AVL desde diccionario"""
        avl = cls()
        avl.root = AVLUserNode.from_dict(data['root'])
        return avl
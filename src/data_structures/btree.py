"""
B-Tree para Gestión de Archivos Git
"""
from src.models.archivo import Archivo



class BTreeNode:
    """Nodo para B-Tree que almacena objetos Git"""
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []
        self.values = [] 

    def to_dict(self):
        """Serializa el nodo a diccionario"""
        return {
            'leaf': self.leaf,
            'keys': self.keys,
            'values': [v.to_dict() if hasattr(v, 'to_dict') else v for v in self.values],
            'children': [child.to_dict() for child in self.children]
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye el nodo desde diccionario"""
        node = cls(data['leaf'])
        node.keys = data['keys']
        node.values = [Archivo.from_dict(v) if isinstance(v, dict) and 'nombre' in v else v for v in data['values']]
        node.children = [cls.from_dict(child) for child in data['children']]
        return node

class GitBTree:
    """B-Tree para gestión eficiente de objetos Git"""
    def __init__(self, t=3):
        self.root = BTreeNode(True)
        self.t = t

    def insert(self, key, value):
        """Inserta un nuevo objeto Git"""
        root = self.root
        
        if len(root.keys) == (2 * self.t) - 1:
            new_root = BTreeNode()
            self.root = new_root
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self._insert_non_full(new_root, key, value)
        else:
            self._insert_non_full(root, key, value)

    def _insert_non_full(self, node, key, value):
        """Inserta en un nodo que no está lleno"""
        i = len(node.keys) - 1
        
        if node.leaf:
            node.keys.append(None)
            node.values.append(None)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                node.values[i + 1] = node.values[i]
                i -= 1
            node.keys[i + 1] = key
            node.values[i + 1] = value
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            if len(node.children[i].keys) == (2 * self.t) - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            self._insert_non_full(node.children[i], key, value)

    def _split_child(self, parent, index):
        """Divide un nodo hijo lleno"""
        t = self.t
        child = parent.children[index]
        
        new_node = BTreeNode(child.leaf)
        parent.keys.insert(index, child.keys[t - 1])
        parent.values.insert(index, child.values[t - 1])
        parent.children.insert(index + 1, new_node)
        
        new_node.keys = child.keys[t:(2 * t) - 1]
        new_node.values = child.values[t:(2 * t) - 1]
        child.keys = child.keys[0:t - 1]
        child.values = child.values[0:t - 1]
        
        if not child.leaf:
            new_node.children = child.children[t:2 * t]
            child.children = child.children[0:t]

    def search(self, key, node=None):
        """Busca un objeto Git por su hash"""
        if node is None:
            node = self.root
        
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        
        if i < len(node.keys) and key == node.keys[i]:
            return node.values[i]
        elif node.leaf:
            return None
        else:
            return self.search(key, node.children[i])

    def delete(self, key):
        """Elimina un objeto Git por su hash"""
        self._delete_recursive(self.root, key)
        
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]

    def _delete_recursive(self, node, key):
        """Método auxiliar recursivo para eliminar"""
        t = self.t
        i = 0
        
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        
        if node.leaf:
            if i < len(node.keys) and key == node.keys[i]:
                node.keys.pop(i)
                node.values.pop(i)
            return
        
        if i < len(node.keys) and key == node.keys[i]:
            self._delete_internal(node, key, i)
        elif len(node.children[i].keys) >= t:
            self._delete_recursive(node.children[i], key)
        else:
            if i != 0 and len(node.children[i - 1].keys) >= t:
                self._borrow_from_prev(node, i)
            elif i != len(node.children) - 1 and len(node.children[i + 1].keys) >= t:
                self._borrow_from_next(node, i)
            else:
                if i != len(node.children) - 1:
                    self._merge(node, i)
                else:
                    self._merge(node, i - 1)
            self._delete_recursive(node.children[i], key)

    def traverse_preorder(self, node=None, result=None):
        """Recorrido preorden del B-Tree"""
        if node is None:
            node = self.root
        if result is None:
            result = []
        
        result.extend(zip(node.keys, node.values))
        
        for child in node.children:
            self.traverse_preorder(child, result)
        
        return result

    def to_dict(self):
        """Serializa el B-Tree a diccionario"""
        return {
            'root': self.root.to_dict(),
            't': self.t
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye el B-Tree desde diccionario"""
        tree = cls(data['t'])
        tree.root = BTreeNode.from_dict(data['root'])
        return tree
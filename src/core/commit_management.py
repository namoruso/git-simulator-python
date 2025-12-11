"""
Gestión de Commits con Lista Enlazada
"""
from datetime import datetime
from src.models.archivo import Archivo
from src.models.commit import Commit


class NodoCommit:
    """
    Nodo para la lista enlazada de commits
    """
    def __init__(self, commit):
        self.commit = commit
        self.siguiente = None

class ListaCommits:
    """
    Lista enlazada para manejar el historial de commits
    """
    def __init__(self):
        self.cabeza = None
        self.ultimo = None
        self.contador = 1

    def agregar_commit(self, mensaje, archivos):
        nuevo_commit = Commit(
            mensaje,
            archivos,
            self.contador,
            self.ultimo.commit if self.ultimo else None
        )
        
        nuevo_nodo = NodoCommit(nuevo_commit)
        
        if not self.cabeza:
            self.cabeza = nuevo_nodo
            self.ultimo = nuevo_nodo
        else:
            self.ultimo.siguiente = nuevo_nodo
            self.ultimo = nuevo_nodo
        
        self.contador += 1
        return nuevo_commit

    def obtener_ultimo(self):
        if not self.ultimo:
            raise ValueError("No hay commits")
        return self.ultimo.commit

    def iterar(self):
        actual = self.cabeza
        while actual:
            yield actual.commit
            actual = actual.siguiente

    def to_dict(self):
        commits = []
        actual = self.cabeza
        while actual:
            commits.append(actual.commit.to_dict())
            actual = actual.siguiente
        
        return {
            'commits': commits,
            'contador': self.contador
        }

    @classmethod
    def from_dict(cls, data):
        lista = cls()
        lista.contador = data['contador']
        
        if not data['commits']:
            return lista
        
        prev_nodo = None
        for commit_data in reversed(data['commits']):
            commit = Commit.from_dict(commit_data)
            nodo = NodoCommit(commit)
            nodo.siguiente = prev_nodo
            prev_nodo = nodo
        
        lista.cabeza = prev_nodo
        
        actual = lista.cabeza
        while actual and actual.siguiente:
            actual = actual.siguiente
        lista.ultimo = actual
        
        return lista

class Commit:
    """
    Clase Commit (sin cambios mayores)
    """
    def __init__(self, mensaje, archivos, id, commitAnterior):
        self.id = id
        self.archivos = archivos
        self.mensaje = mensaje
        self.commitAnterior = commitAnterior
        self.tiempo = datetime.now()

    def to_dict(self):
        return {
            'id': self.id,
            'archivos': [archivo.to_dict() for archivo in self.archivos],
            'mensaje': self.mensaje,
            'commitAnterior': self.commitAnterior.to_dict() if self.commitAnterior else None,
            'tiempo': self.tiempo.isoformat()
        }

    @classmethod
    def from_dict(cls, data):
        if data is None:
            return None
            
        commit = cls(
            data['mensaje'],
            [Archivo.from_dict(archivo) for archivo in data['archivos']],
            data['id'],
            Commit.from_dict(data['commitAnterior']) if data['commitAnterior'] else None
        )
        commit.tiempo = datetime.fromisoformat(data['tiempo'])
        return commit

class CommitManagement:
    """
    Gestión completa de commits
    """
    def __init__(self):
        self.lista_commits = ListaCommits()
        self.current_commit = None

    def commit_mensaje(self, archivos, mensaje=""):
        """Crea un nuevo commit"""
        self.current_commit = self.lista_commits.agregar_commit(mensaje, archivos)
        for arch in archivos:
            print(f"Archivo: {arch.nombre} añadido, mensaje: {self.current_commit.mensaje}")
        return self.current_commit

    def log(self):
        """Muestra el historial de commits"""
        if not self.lista_commits.cabeza:
            raise ValueError("No existen commits")
        
        for commit in self.lista_commits.iterar():
            print(f"Commit [{commit.id}]: {commit.mensaje} [{commit.tiempo}]")
            for arch in commit.archivos:
                print(f"  - {arch.nombre} ({arch.estado})")

    def to_dict(self):
        return self.lista_commits.to_dict()

    @classmethod
    def from_dict(cls, data):
        cm = cls()
        cm.lista_commits = ListaCommits.from_dict(data)
        if cm.lista_commits.ultimo:
            cm.commit = cm.lista_commits.ultimo.commit
        return cm
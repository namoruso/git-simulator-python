from datetime import datetime
import string
from random import choice
import json

class PullRequest:
    """
    Representa un Pull Request (PR) en un sistema de control de versiones.

    Atributos:
    - id (int): Identificador único del PR.
    - title (str): Título del PR.
    - description (str): Descripción del PR.
    - author (str): Nombre del autor del PR.
    - source_branch (str): Rama de origen del PR.
    - target_branch (str): Rama de destino del PR.
    - created_at (datetime): Fecha y hora de creación del PR.
    - status (str): Estado actual del PR (Pendiente, En revisión, Aprobado, Rechazado, Fusionado).
    - comments (str): Comentarios de revisión.
    - merged_at (datetime, opcional): Fecha y hora de fusión del PR.
    - tags (list): Etiquetas asociadas al PR.
    """
    def __init__(self, pr_id, title, description, author, source_branch, target_branch):
        """
        Inicializa un nuevo Pull Request.

        :param pr_id: Identificador del PR
        :param title: Título del PR
        :param description: Descripción del PR
        :param author: Autor del PR
        :param source_branch: Rama de origen
        :param target_branch: Rama de destino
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
        self.merged_at = None
        self.tags = []

    def to_dict(self):
        """
        Convierte el PR a un diccionario para serialización.

        :return: Diccionario con los datos del PR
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
    def from_dict(cls, data):
        """
        Crea un PR a partir de un diccionario serializado.

        :param data: Diccionario con los datos del PR
        :return: Instancia de PullRequest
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

class PullRequestQueue:
    """
    Gestiona una cola de Pull Requests con diversas operaciones.

    Atributos:
    - queue (list): Lista de Pull Requests.
    - next_id (int): Próximo identificador de PR a asignar.
    """
    def __init__(self):
        """
        Inicializa la cola de Pull Requests.
        """
        self.queue = []
        self.next_id = 1

    def generator(self, n: int):
        """
        Genera una cadena aleatoria de caracteres.

        :param n: Longitud de la cadena
        :return: Cadena aleatoria
        """
        return "".join(choice(string.ascii_letters) for _ in range(n))
        
    def create_pr(self, source_branch, target_branch):
        """
        Crea un nuevo Pull Request con datos generados aleatoriamente.

        :param source_branch: Rama de origen
        :param target_branch: Rama de destino
        :return: PR creado
        """
        pr = PullRequest(
            self.next_id,
            self.generator(8),
            self.generator(50),
            self.generator(10),
            source_branch,
            target_branch
        )
        self.next_id += 1
        self.queue.append(pr)
        return pr

    def status_pr(self):
        """
        Obtiene información detallada de todos los PRs.

        :return: Lista de diccionarios con información de PRs
        """
        return [{
            "id": pr.id,
            "title": pr.title,
            "author": pr.author,
            "status": pr.status,
            "source": pr.source_branch,
            "target": pr.target_branch,
            "description": pr.description,
            "created_at": pr.created_at.strftime("%Y-%m-%d %H:%M")
        } for pr in self.queue]
    
    def review_pr(self, pr_id, review):
        """
        Marca un PR para revisión y agrega comentarios.

        :param pr_id: ID del PR
        :param review: Comentarios de revisión
        :return: PR revisado
        :raises ValueError: Si el PR no se encuentra o ya está fusionado
        """
        for pr in self.queue:
            if str(pr.id) == pr_id and pr.status != "Fusionado":
                pr.comments = review
                pr.status = "En revisión"
                return pr
        raise ValueError("PR no encontrado o ya fusionado")
    
    def approve_pr(self, pr_id):
        """
        Aprueba un Pull Request.

        :param pr_id: ID del PR
        :return: PR aprobado
        :raises ValueError: Si el PR no se encuentra o no está en revisión
        """
        for pr in self.queue:
            if str(pr.id) == pr_id and pr.status == "En revisión":
                pr.status = "Aprobado"
                return pr
        raise ValueError("PR no encontrado o no revisado")
    
    def reject_pr(self, pr_id):
        """
        Rechaza un Pull Request.

        :param pr_id: ID del PR
        :return: PR rechazado
        :raises ValueError: Si el PR no se encuentra o no está en revisión
        """
        for pr in self.queue:
            if str(pr.id) == pr_id and pr.status == "En revisión":
                pr.status = "Rechazado"
                return pr
        raise ValueError("PR no encontrado o no revisado")
    
    def cancel_pr(self, pr_id):
        """
        Cancela un Pull Request.

        :param pr_id: ID del PR
        :return: PR cancelado
        :raises ValueError: Si el PR no se encuentra o ya está fusionado
        """
        for i, pr in enumerate(self.queue):
            if str(pr.id) == pr_id and pr.status != "Fusionado":
                return self.queue.pop(i)
        raise ValueError("PR no encontrado o ya fusionado")
    
    def list_prs(self):
        """
        Lista los Pull Requests con información básica.

        :return: Lista de diccionarios con ID, título y estado de PRs
        """
        return [{
            "id": pr.id,
            "title": pr.title,
            "status": pr.status
        } for pr in self.queue]

    def merge_pr(self, pr_id):
        """
        Fusiona un Pull Request aprobado.

        :param pr_id: ID del PR
        :return: PR fusionado
        :raises ValueError: Si el PR no se encuentra o no está aprobado
        """
        for pr in self.queue:
            if str(pr.id) == pr_id and pr.status == "Aprobado":
                pr.status = "Fusionado"
                pr.merged_at = datetime.now()
                return pr
        raise ValueError("PR no encontrado o no aprobado")

    def get_next_pr(self):
        """
        Obtiene el siguiente PR pendiente y lo marca en revisión.

        :return: Próximo PR pendiente
        :raises ValueError: Si no hay PRs pendientes
        """
        for pr in self.queue:
            if pr.status == "Pendiente":
                pr.status = "En revisión"
                return pr
        raise ValueError("No hay PRs pendientes")

    def tag_pr(self, pr_id, tag):
        """
        Agrega una etiqueta a un Pull Request.

        :param pr_id: ID del PR
        :param tag: Etiqueta a agregar
        :return: PR con la etiqueta añadida
        :raises ValueError: Si el PR no se encuentra o ya está fusionado
        """
        for pr in self.queue:
            if str(pr.id) == pr_id and pr.status != "fusionado":
                pr.tags.append(tag)
                return pr
        raise ValueError("PR no encontrado")

    def clear_queue(self):
        """
        Limpia completamente la cola de Pull Requests.
        """
        self.queue = []

    def to_dict(self):
        """
        Convierte la cola de PRs a un diccionario para serialización.

        :return: Diccionario con la cola de PRs y el próximo ID
        """
        return {
            'queue': [pr.to_dict() for pr in self.queue],
            'next_id': self.next_id
        }
    

    @classmethod
    def from_dict(cls, data):
        """
        Crea una cola de PRs a partir de un diccionario serializado.

        :param data: Diccionario con datos de la cola de PRs
        :return: Instancia de PullRequestQueue
        """
        pq = cls()
        pq.queue = [PullRequest.from_dict(pr) for pr in data['queue']]
        pq.next_id = data['next_id']
        return pq
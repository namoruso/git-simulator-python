"""
Git Simulator - Procesador de Comandos

Estructuras implementadas:
- Listas enlazadas: Para repositorios y commits
- Pilas: Para el área de staging (LIFO)
- Colas: Para Pull Requests (FIFO)
- BST: Para colaboradores
- AVL: Para roles y permisos
- B-Tree: Para archivos
- Árbol N-ario: Para ramas
"""
from src.core.repository import Repositorio
from src.data_structures.linked_list import ListaRepositorios
import json
import os
from colorama import Fore, init

init(autoreset=True)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data')
GUARDADO_PATH = os.path.join(DATA_DIR, 'guardado.json')


class Comandos:
    """
    Clase principal que gestiona los comandos usando estructuras de datos:
    - Lista enlazada para repositorios
    - Pila para staging area
    - Cola para Pull Requests
    """
    def __init__(self):
        self.lista_repos = ListaRepositorios()  
        self.repo_actual = None

    def guardar_estado(self):
        """Guarda el estado actual en un archivo JSON"""
        try:
            estado = {
                "lista_repos": self.lista_repos.to_dict(),
                "repo_actual": self.repo_actual.to_dict() if self.repo_actual else None
            }
            with open(GUARDADO_PATH, "w") as f:
                json.dump(estado, f, indent=4, default=str)
        except Exception as e:
            print(f"{Fore.RED}Error al guardar estado: {e}{Fore.RESET}")

    def cargar_estado(self):
        """Carga el estado desde el archivo JSON"""
        try:
            with open(GUARDADO_PATH, "r") as f:
                data = json.load(f)
                self.lista_repos = ListaRepositorios.from_dict(data["lista_repos"])
                self.repo_actual = Repositorio.from_dict(data["repo_actual"]) if data["repo_actual"] else None
        except FileNotFoundError:
            print(f"{Fore.YELLOW}No se encontró estado previo, iniciando nuevo.{Fore.RESET}")
        except json.JSONDecodeError:
            print(f"{Fore.YELLOW}Archivo de estado corrupto, iniciando nuevo.{Fore.RESET}")
        except Exception as e:
            print(f"{Fore.RED}Error al cargar estado: {e}{Fore.RESET}")

    def iniciar(self):
        """Método principal que inicia la aplicación"""
        print(f"\n{Fore.CYAN}=== Git Simulator (v2.0 - Estructuras de Datos) ===")
        print(f"Implementando: Listas enlazadas, Pilas y Colas{Fore.RESET}")
        self.cargar_estado()
        
        while True:
            try:
                cmd = input(f"{Fore.GREEN}> git {Fore.RESET}").strip()
                self.procesar_comando(cmd)
            except Exception as e:
                print(f"{Fore.RED}Error: {e}{Fore.RESET}")

    def procesar_comando(self, cmd):
        """Procesa cada comando usando las estructuras de datos apropiadas"""
        if not cmd:
            return

        if cmd == "exit":
            self.guardar_estado()
            print(f"{Fore.YELLOW}¡Datos guardados! Hasta luego.{Fore.RESET}")
            exit()

        elif cmd == "help":
            self.mostrar_ayuda()

        elif cmd.startswith("init "):
            self.procesar_init(cmd)

        elif not self.repo_actual:
            raise ValueError("No hay repositorio seleccionado. Usa 'init' o 'remote set-url origin'.")

        elif cmd.startswith("add "):
            self.procesar_add(cmd)

        elif cmd.startswith("commit -m "):
            self.procesar_commit(cmd)

        elif cmd == "status":
            self.mostrar_status()

        elif cmd == "log":
            self.mostrar_log()

        elif cmd == "rm":
            self.eliminar_archivo_staging()

        elif cmd.startswith("branch "):
            self.crear_rama(cmd)

        elif cmd.startswith("checkout "):
            self.cambiar_rama(cmd)

        elif cmd.startswith("merge "):
            self.fusionar_rama(cmd)

        elif cmd.startswith("pr "):
            self.procesar_pr(cmd)

        elif cmd.startswith("remote set-url origin "):
            self.cambiar_repositorio(cmd)
        
        elif cmd == "branch --list":
            self.listar_ramas_hierarquico()
        elif cmd.startswith("branch -d "):
            self.eliminar_rama(cmd)
        
        elif cmd == "contributors":
            self.listar_colaboradores()
    
        elif cmd.startswith("add-contributor "):
            self.agregar_colaborador(cmd)
        
        elif cmd.startswith("remove-contributor "):
            self.eliminar_colaborador(cmd)
        
        elif cmd.startswith("find-contributor "):
            self.buscar_colaborador(cmd)
        
        elif cmd.startswith("role add "):
            self.agregar_rol(cmd)
        
        elif cmd.startswith("role update "):
            self.actualizar_rol(cmd)
        
        elif cmd.startswith("role remove "):
            self.eliminar_rol(cmd)
        
        elif cmd.startswith("role show "):
            self.mostrar_rol(cmd)
        
        elif cmd.startswith("role check "):
            self.verificar_permiso(cmd)
        
        elif cmd == "role list":
            self.listar_roles()

        else:
            raise ValueError(f"Comando no reconocido: '{cmd}'. Escribe 'help' para ver opciones.")
        

    def mostrar_ayuda(self):
        """Muestra el menú de ayuda"""
        print(f"""
{Fore.CYAN}Comandos disponibles:{Fore.RESET}
  init <nombre>          - Crear repositorio (lista enlazada)
  add <archivo> <estado> - Añadir archivo al staging (pila)
  commit -m \"mensaje\"   - Crear commit (lista enlazada)
  status                 - Ver estado actual
  log                    - Historial de commits
  rm                     - Elimina el último archivo del area_staging (pila)
  branch <nombre>        - Crear rama
  checkout <nombre>      - Cambiar de rama
  merge <rama>           - Fusionar ramas
  pr create <origen> <destino> - Crear Pull Request (cola)
  pr list                - Listar PRs (cola)
  pr status              - Mostrar estado de PRs
  pr review <id> \"<texto>\" - Revisar PR
  pr approve <id>        - Aprobar PR
  pr reject <id>         - Rechazar PR
  pr merge <id>          - Fusionar PR
  pr tag <id> <tag>      - Añadir etiqueta
  pr cancel <id>         - Cancelar PR
  pr next                - Siguiente PR pendiente (cola)
  pr clear               - Limpiar cola de PRs
  rgit contributors            - Listar colaboradores
  git add-contributor <n> <r> - Añadir colaborador
  git remove-contributor <n>  - Eliminar colaborador
  git find-contributor <n>    - Buscar colaborador
  git role add <e> <r> <p...> - Añadir rol con permisos
  git role update <e> <r>      - Actualizar rol
  git role remove <e>          - Eliminar rol
  git role show <e>            - Mostrar rol
  git role check <e> <p>       - Verificar permiso
  git role list                - Listar todos los roles
  exit                   - Salir
        """)

    def procesar_init(self, cmd):
        """Crea un nuevo repositorio (lista enlazada)"""
        partes = cmd.split(" ")
        if len(partes) < 2:
            raise ValueError("Uso: init <nombre>")
        nombre = partes[1]
        if not nombre:
            raise ValueError("El nombre del repositorio no puede estar vacío")
        repo = Repositorio(nombre)
        self.lista_repos.agregar_repositorio(repo)
        self.repo_actual = repo
        print(f"{Fore.GREEN}Repositorio '{nombre}' creado. Rama actual: main{Fore.RESET}")

    def procesar_add(self, cmd):
        """Añade archivo al staging (pila)"""
        partes = cmd.split(" ")
        if len(partes) != 3:
            raise ValueError("Uso: add <archivo> <estado> (estados: añadido/modificado/eliminado)")
        archivo, estado = partes[1], partes[2]
        

        self.repo_actual.branch_tree.current_branch.areaStaging.apilar(archivo, estado)
        print(f"{Fore.GREEN}Archivo '{archivo}' añadido al staging ({estado}).{Fore.RESET}")

    def procesar_commit(self, cmd):
        """Crea un nuevo commit"""
        mensaje = cmd.split(" ", 2)[2].strip('"')
        current_branch = self.repo_actual.branch_tree.current_branch
        archivos = current_branch.areaStaging.listar_archivos()
        
        if not archivos:
            raise ValueError("No hay archivos en staging para commit.")
        
        current_branch.commitManagement.commit_mensaje(archivos, mensaje)
        current_branch.areaStaging.limpiar()
        print(f"{Fore.GREEN}Commit creado: \"{mensaje}\"{Fore.RESET}")

    def mostrar_status(self):
        """Muestra el estado actual"""
        print(f"\n{Fore.CYAN}=== Estado actual ==={Fore.RESET}")
        print(f"Repositorio: {Fore.YELLOW}{self.repo_actual.nombre}{Fore.RESET}")
        print(f"Rama actual: {Fore.YELLOW}{self.repo_actual.ramaActual.name}{Fore.RESET}")
        

        print("\nArchivos en staging:")
        archivos = self.repo_actual.ramaActual.areaStaging.listar_archivos()
        if not archivos:
            print("  (vacío)")
        for archivo in archivos:
            print(f"  {archivo.nombre} ({archivo.estado})")

    def mostrar_log(self):
        """Muestra el historial de commits (lista enlazada)"""
        print(f"\n{Fore.CYAN}=== Historial de commits ==={Fore.RESET}")
        self.repo_actual.ramaActual.commitManagement.log()

    def eliminar_archivo_staging(self):
        """Elimina último archivo del staging (operación de pila)"""
        archivo = self.repo_actual.ramaActual.areaStaging.desapilar()
        print(f"{Fore.RED}Archivo '{archivo.nombre}' removido del staging.{Fore.RESET}")

    def crear_rama(self, cmd):
        """Crea una nueva rama"""
        nombre_rama = cmd.split(" ")[1]
        self.repo_actual.branch(nombre_rama)
        print(f"{Fore.GREEN}Rama '{nombre_rama}' creada.{Fore.RESET}")

    def cambiar_rama(self, cmd):
        """Cambia a otra rama"""
        nombre_rama = cmd.split(" ")[1]
        self.repo_actual.checkout(nombre_rama)
        print(f"{Fore.GREEN}Cambiado a rama '{nombre_rama}'.{Fore.RESET}")

    def fusionar_rama(self, cmd):
        """Fusiona una rama con la actual"""
        nombre_rama = cmd.split(" ")[1]
        resultado = self.repo_actual.merge(nombre_rama)
        print(f"{Fore.GREEN}{resultado}{Fore.RESET}")

    def procesar_pr(self, cmd):
        """Procesa comandos de Pull Request (cola)"""
        partes = cmd.split(" ")
        
        if partes[1] == "create" and len(partes) == 4:
            origen, destino = partes[2], partes[3]
            pr = self.repo_actual.pullRequest.crear_pr(origen, destino)
            print(f"{Fore.GREEN}PR #{pr.id} creado: {origen} → {destino}{Fore.RESET}")

        elif partes[1] == "list":
            print(f"\n{Fore.CYAN}=== Pull Requests ==={Fore.RESET}")
            prs = self.repo_actual.pullRequest.listar_prs()
            if not prs:
                print("  (No hay PRs)")
            for pr in prs:
                print(f"  #{pr['id']}: {pr['title']} ({pr['status']})")

        elif partes[1] == "status":
            self.mostrar_status_pr()

        elif partes[1] == "review" and len(partes) >= 4:
            pr_id = partes[2]
            comentario = " ".join(partes[3:]).strip('"')
            self.repo_actual.pullRequest.review_pr(pr_id, comentario)
            print(f"{Fore.YELLOW}Comentario añadido al PR #{pr_id}.{Fore.RESET}")

        elif partes[1] == "approve" and len(partes) == 3:
            pr_id = partes[2]
            self.repo_actual.pullRequest.approve_pr(pr_id)
            print(f"{Fore.GREEN}PR #{pr_id} aprobado.{Fore.RESET}")

        elif partes[1] == "reject" and len(partes) == 3:
            pr_id = partes[2]
            self.repo_actual.pullRequest.reject_pr(pr_id)
            print(f"{Fore.RED}PR #{pr_id} rechazado.{Fore.RESET}")

        elif partes[1] == "merge" and len(partes) == 3:
            pr_id = partes[2]
            self.repo_actual.pullRequest.merge_pr(pr_id)
            print(f"{Fore.GREEN}PR #{pr_id} fusionado.{Fore.RESET}")

        elif partes[1] == "tag" and len(partes) == 4:
            pr_id, etiqueta = partes[2], partes[3]
            self.repo_actual.pullRequest.tag_pr(pr_id, etiqueta)
            print(f"{Fore.GREEN}Etiqueta '{etiqueta}' añadida al PR #{pr_id}.{Fore.RESET}")

        elif partes[1] == "cancel" and len(partes) == 3:
            pr_id = partes[2]
            self.repo_actual.pullRequest.cancel_pr(pr_id)
            print(f"{Fore.RED}PR #{pr_id} cancelado.{Fore.RESET}")

        elif partes[1] == "next":
            pr = self.repo_actual.pullRequest.get_next_pr()
            print(f"{Fore.CYAN}PR #{pr.id} marcado para revisión.{Fore.RESET}")

        elif partes[1] == "clear":
            self.repo_actual.pullRequest.limpiar_cola()
            print(f"{Fore.YELLOW}Cola de PRs limpiada.{Fore.RESET}")

        else:
            raise ValueError("Comando PR no reconocido. Use 'help' para ver opciones.")

    def mostrar_status_pr(self):
        """Muestra el estado de los PRs (cola)"""
        if not self.repo_actual:
            raise ValueError("No hay repositorio seleccionado.")
        
        prs = self.repo_actual.pullRequest.status_pr()
        if not prs:
            print(f"{Fore.YELLOW}No hay Pull Requests.{Fore.RESET}")
            return
        
        print(f"\n{Fore.CYAN}=== Estado de PRs ==={Fore.RESET}")
        for pr in prs:
            color = {
                "Pendiente": Fore.YELLOW,
                "En revisión": Fore.BLUE,
                "Aprobado": Fore.GREEN,
                "Rechazado": Fore.RED,
                "Fusionado": Fore.MAGENTA
            }.get(pr["status"], Fore.RESET)
            
            print(
                f"  #{pr['id']}: {pr['title']} ({pr['author']}) → {color}{pr['status']}{Fore.RESET}\n"
                f"  Rama: {pr['source']} → {pr['target']}\n"
                f"  Descripción: {pr['description'][:50]}...\n"
                f"  Creado: {pr['created_at']}\n"
            )

    def cambiar_repositorio(self, cmd):
        """Cambia el repositorio actual"""
        repo_name = cmd.split(" ")[-1]
        self.repo_actual = self.lista_repos.obtener_repositorio(repo_name)
        print(f"{Fore.GREEN}Repositorio actual cambiado a: {repo_name}{Fore.RESET}")

    def listar_ramas_hierarquico(self):
        """Lista ramas en formato jerárquico (preorden)"""
        if not self.repo_actual:
            raise ValueError("No hay repositorio seleccionado")
        
        branches = self.repo_actual.branch_tree.list_branches_preorder()
        print("\n".join(branches))

    def agregar_colaborador(self, cmd):
        """Añade un nuevo colaborador"""
        partes = cmd.split(" ", 2)
        if len(partes) < 3:
            raise ValueError("Formato: git add-contributor <nombre> <rol>")
        
        nombre = partes[1]
        rol = partes[2]
        self.repo_actual.add_collaborator(nombre, "system", rol)
        print(f"Colaborador '{nombre}' añadido con rol '{rol}'")



    def listar_colaboradores(self):
        """Lista colaboradores ordenados alfabéticamente"""
        if not self.repo_actual:
            raise ValueError("No hay repositorio seleccionado")
        
        collaborators = self.repo_actual.collaborators_bst.list_inorder()
        for collab in collaborators:
            print(f"{collab.name} ({collab.role}) - {collab.author}")

    def agregar_rol(self, cmd):
        """Agrega un nuevo rol con permisos"""
        partes = cmd.split(" ")
        if len(partes) < 4:
            raise ValueError("Uso: git role add <email> <role> <permissions...>")
        
        email, role = partes[2], partes[3]
        permissions = partes[4:] if len(partes) > 4 else []
        self.repo_actual.add_user_role(email, role, permissions)
        print(f"Rol '{role}' con permisos {permissions} asignado a {email}")
    
    def listar_roles(self):
        """Lista todos los roles y permisos"""
        if not self.repo_actual:
            raise ValueError("No hay repositorio seleccionado")
        
        roles = self.repo_actual.roles_avl.list_users_postorder()
        for role in roles:
            print(f"{role['email']}: {role['role']} - Permisos: {', '.join(role['permissions'])}")

    def verificar_permiso(self, cmd):
        """Verifica si un usuario tiene un permiso"""
        partes = cmd.split(" ")
        if len(partes) != 4:
            raise ValueError("Uso: git role check <email> <permission>")
        
        email, permission = partes[2], partes[3]
        tiene_permiso = self.repo_actual.roles_avl.check_permission(email, permission)
        print(f"El usuario {email} tiene permiso '{permission}': {tiene_permiso}")

if __name__ == "__main__":
    app = Comandos()
    app.iniciar()
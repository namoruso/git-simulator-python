"""
# Git Simulator

Sistema de simulación de control de versiones inspirado en Git.

## Características Principales
- Gestión de repositorios
- Control de versiones
- Manejo de Pull Requests
- Persistencia de estado

## Dependencias
- colorama: Para salida en color
- json: Para serialización de estado
"""
from repositorio import Repositorio
from lista import Lista_Repositorios
import json
from colorama import Fore, init

init(autoreset=True)

class Comandos:
    """
    Clase principal que gestiona los comandos y el estado del Git Simulator.

    Atributos:
    - lista_repos (Lista_Repositorios): Colección de repositorios
    - repo_actual (Repositorio): Repositorio seleccionado actualmente
    """
    def __init__(self):
        """
        Inicializa la aplicación con una lista de repositorios vacía.
        Configura el estado inicial del sistema de control de versiones.
        """
        self.lista_repos = Lista_Repositorios()
        self.repo_actual = None

    def guardar_estado(self):
        with open("guardado.json", "w") as f:
            json.dump({
                "lista_repos": self.lista_repos.to_dict(),
                "repo_actual": self.repo_actual.to_dict() if self.repo_actual else None
            }, f, indent=4)

    def cargar_estado(self):
        """
        Carga el estado previamente guardado desde guardado.json.
        
        Maneja casos de:
        - Archivo no encontrado
        - Error en decodificación JSON
        """
        try:
            with open("guardado.json", "r") as f:
                data = json.load(f)
                self.lista_repos = Lista_Repositorios.from_dict(data["lista_repos"])
                self.repo_actual = Repositorio.from_dict(data["repo_actual"]) if data["repo_actual"] else None
        except (FileNotFoundError, json.JSONDecodeError):
            pass

    def iniciar(self):
        """
        Punto de entrada principal de la aplicación.
        
        Flujo:
        1. Mostrar banner de inicio
        2. Cargar estado previo
        3. Iniciar bucle de comandos
        4. Manejar errores
        """
        print(f"\n{Fore.CYAN}=== Git Simulator (v1.0) ==={Fore.RESET}")
        self.cargar_estado()
        while True:
            try:
                cmd = input(f"{Fore.GREEN}> git {Fore.RESET}").strip()
                self.procesar_comando(cmd)
            except Exception as e:
                print(f"{Fore.RED}Error: {e}{Fore.RESET}")

    def procesar_comando(self, cmd):
        """
        Procesa y enruta los comandos ingresados por el usuario.
        
        Características:
        - Manejo de múltiples comandos
        - Validación de estado
        - Gestión de errores
        
        Args:
            cmd (str): Comando a procesar
        
        Raises:
            ValueError: Para comandos inválidos o estados incorrectos
        """
        if cmd == "exit":
            self.guardar_estado()
            print(f"{Fore.YELLOW}¡Datos guardados! Hasta luego.{Fore.RESET}")
            exit()

        elif cmd == "help":
            print(f"""
{Fore.CYAN}Comandos disponibles:{Fore.RESET}
  init <nombre>          - Crear repositorio
  add <archivo> <estado> - Añadir archivo al staging
  commit -m \"mensaje\"   - Crear commit
  branch <nombre>        - Crear rama
  checkout <nombre>      - Cambiar de rama
  merge <rama>           - Fusionar ramas
  status                 - Ver estado actual
  log                    - Historial de commits
  rm                     - Elimina el ultimo de archivo del area_staging
  pr create <origen> <destino> - Crear Pull Request
  pr list                - Listar PRs
  pr status              - Mostrar estado de PRs
  pr review <id> \"<texto>\" - Revisar PR
  pr approve <id>        - Aprobar PR
  pr reject <id>         - Rechazar PR
  pr merge <id>          - Fusionar PR
  pr tag <id> <tag>      - Añadir etiqueta
  pr cancel <id>         - Cancelar PR
  pr next                - Siguiente PR pendiente
  pr clear               - Limpiar cola de PRs
  remote set-url origin <repo> - Cambiar repositorio
  exit                   - Salir
            """)

        elif cmd.startswith("init "):
            nombre = cmd.split(" ")[1]
            repo = Repositorio(nombre)
            self.lista_repos.agregar(repo)
            self.repo_actual = repo
            print(f"{Fore.GREEN}Repositorio '{nombre}' creado. Rama actual: main{Fore.RESET}")

        elif not self.repo_actual:
            raise ValueError("No hay repositorio seleccionado. Usa 'init' o 'remote set-url origin'.")

        elif cmd.startswith("add "):
            partes = cmd.split(" ")
            if len(partes) != 3:
                raise ValueError("Uso: add <archivo> <estado> (estados: añadido/modificado/eliminado)")
            archivo, estado = partes[1], partes[2]
            self.repo_actual.ramaActual.areaStaging.add(archivo, estado)
            print(f"{Fore.GREEN}Archivo '{archivo}' añadido al staging ({estado}).{Fore.RESET}")

        elif cmd.startswith("commit -m "):
            mensaje = cmd.split(" ", 2)[2].strip('"')
            archivos = self.repo_actual.ramaActual.areaStaging.archivos
            if not archivos:
                raise ValueError("No hay archivos en staging para commit.")
            self.repo_actual.ramaActual.commitManagement.commit_mensaje(archivos, mensaje)
            self.repo_actual.ramaActual.areaStaging.clear()
            print(f"{Fore.GREEN}Commit creado: \"{mensaje}\"{Fore.RESET}")

        elif cmd == "status":
            print(f"\n{Fore.CYAN}=== Estado actual ==={Fore.RESET}")
            print(f"Repositorio: {Fore.YELLOW}{self.repo_actual.nombre}{Fore.RESET}")
            print(f"Rama actual: {Fore.YELLOW}{self.repo_actual.ramaActual.nombre}{Fore.RESET}")
            print("\nArchivos en staging:")
            for archivo in self.repo_actual.ramaActual.areaStaging.archivos:
                print(f"  {archivo.nombre} ({archivo.estado})")

        elif cmd == "log":
            print(f"\n{Fore.CYAN}=== Historial de commits ==={Fore.RESET}")
            self.repo_actual.ramaActual.commitManagement.log()

        elif cmd == "rm":
            self.repo_actual.ramaActual.areaStaging.remove()

        elif cmd.startswith("branch "):
            nombre_rama = cmd.split(" ")[1]
            self.repo_actual.branch(nombre_rama)
            print(f"{Fore.GREEN}Rama '{nombre_rama}' creada.{Fore.RESET}")

        elif cmd.startswith("checkout "):
            nombre_rama = cmd.split(" ")[1]
            self.repo_actual.checkout(nombre_rama)
            print(f"{Fore.GREEN}Cambiado a rama '{nombre_rama}'.{Fore.RESET}")

        elif cmd.startswith("merge "):
            nombre_rama = cmd.split(" ")[1]
            self.repo_actual.merge(nombre_rama)
            print(f"{Fore.GREEN}Rama '{nombre_rama}' fusionada con '{self.repo_actual.ramaActual.nombre}'.{Fore.RESET}")

        elif cmd.startswith("pr create "):
            _, _, origen, destino = cmd.split(" ")
            pr = self.repo_actual.pullRequest.create_pr(origen, destino)
            print(f"{Fore.GREEN}PR #{pr.id} creado: {origen} → {destino}{Fore.RESET}")

        elif cmd == "pr list":
            print(f"\n{Fore.CYAN}=== Pull Requests ==={Fore.RESET}")
            for pr in self.repo_actual.pullRequest.list_prs():
                print(f"  #{pr['id']}: {pr['title']} ({pr['status']})")

        elif cmd == "pr status":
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

        elif cmd.startswith("pr review "):
            partes = cmd.split(" ", 3)
            if len(partes) < 4:
                raise ValueError("Uso: pr review <id> \"<comentario>\"")
            pr_id, comentario = partes[2], partes[3].strip('"')
            self.repo_actual.pullRequest.review_pr(pr_id, comentario)
            print(f"{Fore.YELLOW}Comentario añadido al PR #{pr_id}.{Fore.RESET}")

        elif cmd.startswith("pr approve "):
            pr_id = cmd.split(" ")[2]
            self.repo_actual.pullRequest.approve_pr(pr_id)
            print(f"{Fore.GREEN}PR #{pr_id} aprobado.{Fore.RESET}")

        elif cmd.startswith("pr reject "):
            pr_id = cmd.split(" ")[2]
            self.repo_actual.pullRequest.reject_pr(pr_id)
            print(f"{Fore.RED}PR #{pr_id} rechazado.{Fore.RESET}")

        elif cmd.startswith("pr merge "):
            pr_id = cmd.split(" ")[2]
            self.repo_actual.pullRequest.merge_pr(pr_id)
            print(f"{Fore.GREEN}PR #{pr_id} fusionado.{Fore.RESET}")

        elif cmd.startswith("pr tag "):
            _, _, pr_id, etiqueta = cmd.split(" ")
            self.repo_actual.pullRequest.tag_pr(pr_id, etiqueta)
            print(f"{Fore.GREEN}Etiqueta '{etiqueta}' añadida al PR #{pr_id}.{Fore.RESET}")

        elif cmd.startswith("pr cancel "):
            pr_id = cmd.split(" ")[2]
            self.repo_actual.pullRequest.cancel_pr(pr_id)
            print(f"{Fore.RED}PR #{pr_id} cancelado.{Fore.RESET}")

        elif cmd == "pr next":
            self.repo_actual.pullRequest.get_next_pr()
            print(f"{Fore.CYAN}PR marcado para revisión.{Fore.RESET}")

        elif cmd == "pr clear":
            self.repo_actual.pullRequest.clear_queue()
            print(f"{Fore.YELLOW}Cola de PRs limpiada.{Fore.RESET}")

        elif cmd.startswith("remote set-url origin "):
            repo_name = cmd.split(" ")[-1]
            self.repo_actual = self.lista_repos.obtener(repo_name)
            print(f"{Fore.GREEN}Repositorio actual cambiado a: {repo_name}{Fore.RESET}")

        else:
            raise ValueError(f"Comando no reconocido: '{cmd}'. Escribe 'help' para ver opciones.")

if __name__ == "__main__":
    """
    Función principal para iniciar la aplicación.
    
    Pasos:
    1. Crear instancia de Comandos
    2. Iniciar aplicación
    """
    app = Comandos()
    app.iniciar()
"""
Git Simulator - Punto de entrada principal

Simulador de Git que implementa diversas estructuras de datos.
Para ejecutar: python main.py
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.core.commands import Comandos


def main():
    """Función principal que inicia la aplicación."""
    try:
        app = Comandos()
        app.iniciar()
    except KeyboardInterrupt:
        print("\n\n¡Aplicación terminada por el usuario!")
    except Exception as e:
        print(f"\nError fatal: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

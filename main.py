from cidr import calcular_cidr
from vlsm import calcular_vlsm
import os

def limpiar_pantalla():
    """Limpia la pantalla según el sistema operativo"""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_banner():
    """Muestra el menu principal de la aplicación"""
    print("\n" + "="*60)
    print("║" + " "*58 + "║")
    print("║" + "       CALCULADORA DE REDES IP - CIDR Y VLSM       ".center(58) + "║")
    print("║" + " "*58 + "║")
    print("="*60)
    print("║  Instituto Politécnico Nacional".ljust(59) + "║")
    print("║  Escuela Superior de Cómputo".ljust(59) + "║")
    print("="*60 + "\n")

def menu():
    while True:
        limpiar_pantalla()
        mostrar_banner()
        
        print("┌" + "─"*58 + "┐")
        print("│" + "  MENÚ PRINCIPAL".center(58) + "│")
        print("├" + "─"*58 + "┤")
        print("│                                                          │")
        print("│  [1]   Calculadora CIDR                                  │")
        print("│        Calcula red, broadcast, hosts y máscaras          │")
        print("│                                                          │")
        print("│  [2]   Calculadora VLSM                                  │")
        print("│        Subdivide redes según requerimientos              │")
        print("│                                                          │")
        print("│  [3]   Salir                                             │")
        print("│                                                          │")
        print("└" + "─"*58 + "┘")
        
        opcion = input("\n   Selecciona una opción (1-3): ").strip()

        if opcion == "1":
            limpiar_pantalla()
            mostrar_banner()
            calcular_cidr()
            input("\n   Presiona ENTER para volver al menú...")
            
        elif opcion == "2":
            limpiar_pantalla()
            mostrar_banner()
            calcular_vlsm()
            input("\n   Presiona ENTER para volver al menú...")
            
        elif opcion == "3":
            limpiar_pantalla()
            print("\n" + "="*60)
            print("│   Saliste exitosamente".ljust(59) + "│")            
            print("="*60 + "\n")
            break
        else:
            print("\n   Opción inválida. Por favor selecciona 1, 2 o 3.")
            input("   Presiona ENTER para continuar...")

if __name__ == "__main__":
    menu()
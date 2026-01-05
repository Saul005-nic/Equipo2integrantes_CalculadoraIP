import math
import ipaddress

def calcular_vlsm():
    print("╔" + "═"*58 + "╗")
    print("║" + "   CALCULADORA VLSM".center(58) + "║")
    print("║" + "  (Variable Length Subnet Mask)".center(58) + "║")
    print("╚" + "═"*58 + "╝")
    
    try:
        # Entrada de red base
        print("\n Configuración de la red base:")
        base = input("   Red base (ej. 192.168.0.0/24): ").strip()
        
        try:
            red_base = ipaddress.IPv4Network(base, strict=False)
        except ValueError:
            print("\n Error: Formato de red inválido")
            return

        # Número de subredes
        print("\n Configuración de subredes:")
        try:
            n = int(input("   ¿Cuántas subredes necesitas? "))
            if n <= 0:
                print("\n Error: Debe ser al menos 1 subred")
                return
        except ValueError:
            print("\n Error: Ingresa un número válido")
            return

        subredes = []
        print("\n Ingresa los datos de cada subred:\n")
        
        # Recolectar información de cada subred
        for i in range(n):
            print(f"   ┌─ Subred #{i+1} " + "─"*(45-len(str(i+1))))
            nombre = input(f"   │ Nombre: ").strip()
            if not nombre:
                nombre = f"Subred_{i+1}"
            
            try:
                hosts = int(input(f"   │ Hosts requeridos: "))
                if hosts <= 0:
                    print("   └─   Usando valor por defecto: 2 hosts")
                    hosts = 2
                subredes.append((nombre, hosts + 2))  # +2 para network y broadcast
                print(f"   └─  Registrado: {nombre} ({hosts} hosts útiles)")
            except ValueError:
                print("   └─  Valor inválido, subred omitida")
            print()

        if not subredes:
            print(" No se ingresaron subredes válidas")
            return

        # Ordenar de mayor a menor
        subredes.sort(key=lambda x: x[1], reverse=True)

        # Variables de control
        current_ip = int(red_base.network_address)
        limite = int(red_base.network_address) + red_base.num_addresses

        # Mostrar resumen antes de calcular
        print("\n" + "┌" + "─"*58 + "┐")
        print("│" + "   RESUMEN DE SUBREDES ORDENADAS".center(58) + "│")
        print("├" + "─"*58 + "┤")
        for i, (nombre, needed) in enumerate(subredes, 1):
            print(f"│  {i}. {nombre:<30} → {needed-2} hosts útiles".ljust(59) + "│")
        print("└" + "─"*58 + "┘")
        input("\n⏸  Presiona ENTER para calcular las asignaciones...")

        # Cálculo y asignación
        print("\n" + "╔" + "═"*58 + "╗")
        print("║" + "   RESULTADOS VLSM - ASIGNACIÓN DE SUBREDES".center(58) + "║")
        print("╚" + "═"*58 + "╝\n")

        espacio_usado = 0
        
        for idx, (nombre, needed) in enumerate(subredes, 1):
            # Calcular bits necesarios
            bits = math.ceil(math.log2(needed))
            prefix = 32 - bits
            block_size = 2 ** bits

            # Verificar espacio disponible
            if current_ip + block_size > limite:
                print("┌" + "─"*58 + "┐")
                print("│" + "    ERROR: ESPACIO INSUFICIENTE".center(58) + "│")
                print("├" + "─"*58 + "┤")
                print(f"│  No se pudo asignar: {nombre}".ljust(59) + "│")
                print(f"│  Espacio requerido: {block_size} direcciones".ljust(59) + "│")
                print(f"│  Espacio disponible: {limite - current_ip} direcciones".ljust(59) + "│")
                print("└" + "─"*58 + "┘")
                return

            # Calcular direcciones
            network = ipaddress.IPv4Address(current_ip)
            broadcast = ipaddress.IPv4Address(current_ip + block_size - 1)
            first = ipaddress.IPv4Address(current_ip + 1)
            last = ipaddress.IPv4Address(current_ip + block_size - 2)

            # Mostrar resultado de la subred
            print("┌" + "─"*58 + "┐")
            print(f"│    Subred #{idx}: {nombre}".ljust(59) + "│")
            print("├" + "─"*58 + "┤")
            print(f"│   Network:       {str(network)}/{prefix}".ljust(59) + "│")
            print(f"│   Primer host:   {first}".ljust(59) + "│")
            print(f"│   Último host:   {last}".ljust(59) + "│")
            print(f"│   Broadcast:     {broadcast}".ljust(59) + "│")
            print(f"│   Hosts válidos: {block_size - 2}".ljust(59) + "│")
            print(f"│   Bloque total:  {block_size} direcciones".ljust(59) + "│")
            print(f"│   Desperdicio:   {block_size - needed} direcciones".ljust(59) + "│")
            print("└" + "─"*58 + "┘\n")

            espacio_usado += block_size
            current_ip += block_size

        # Resumen final
        espacio_total = red_base.num_addresses
        espacio_libre = espacio_total - espacio_usado
        porcentaje_uso = (espacio_usado / espacio_total) * 100

        print("╔" + "═"*58 + "╗")
        print("║" + "   RESUMEN DE USO DE LA RED BASE".center(58) + "║")
        print("╠" + "═"*58 + "╣")
        print(f"║  Red base:         {red_base}".ljust(59) + "║")
        print(f"║  Espacio total:    {espacio_total} direcciones".ljust(59) + "║")
        print(f"║  Espacio usado:    {espacio_usado} direcciones ({porcentaje_uso:.1f}%)".ljust(59) + "║")
        print(f"║  Espacio libre:    {espacio_libre} direcciones".ljust(59) + "║")
        print(f"║  Subredes creadas: {len(subredes)}".ljust(59) + "║")
        print("╚" + "═"*58 + "╝")

    except Exception as e:
        print(f"\n Error: {e}")


def ip_a_bin(ip):
    """
    Convierte una dirección IP en formato decimal (ej. 192.168.1.1)
    a una cadena binaria de 32 bits.
    """
    # Separa la IP por octetos, convierte cada uno a binario de 8 bits
    # y los une en una sola cadena
    return ''.join(f'{int(octeto):08b}' for octeto in ip.split('.'))


def bin_a_ip(binario):
    """
    Convierte una cadena binaria de 32 bits a una IP en formato decimal.
    """
    # Divide el binario en bloques de 8 bits y los pasa a decimal
    return '.'.join(str(int(binario[i:i+8], 2)) for i in range(0, 32, 8))


def validar_ip(ip):
    """
    Verifica que la IP ingresada tenga un formato correcto.
    Debe tener 4 octetos y cada uno estar entre 0 y 255.
    """
    try:
        # Separa la IP en octetos
        octetos = ip.split('.')

        # Revisa que existan exactamente 4 octetos
        if len(octetos) != 4:
            return False

        # Valida que cada octeto esté dentro del rango permitido
        for octeto in octetos:
            num = int(octeto)
            if num < 0 or num > 255:
                return False

        return True
    except:
        # Si ocurre cualquier error, la IP se considera inválida
        return False


def validar_prefijo(prefijo):
    """
    Verifica que el prefijo CIDR esté en el rango válido (0 a 32).
    """
    try:
        p = int(prefijo)
        return 0 <= p <= 32
    except:
        # Si no se puede convertir a entero, el prefijo no es válido
        return False


def calcular_cidr():
    """
    Función principal que realiza el cálculo CIDR
    y muestra los resultados al usuario.
    """

    # Encabezado visual del programa
    print("╔" + "═"*58 + "╗")
    print("║" + "   CALCULADORA CIDR".center(58) + "║")
    print("╚" + "═"*58 + "╝")

    try:
        # Solicita al usuario la IP con prefijo
        print("\n Ingresa los datos de la red:")
        entrada = input(
            "   Formato: IP/Prefijo (ej. 192.168.10.0/24): "
        ).strip()

        # Verifica que el formato contenga el caracter '/'
        if '/' not in entrada:
            print("\n Error: Formato incorrecto. Usa IP/Prefijo")
            return

        # Separa la IP del prefijo
        ip, prefijo = entrada.split('/')

        # Valida la IP ingresada
        if not validar_ip(ip):
            print("\n Error: La dirección IP no es válida")
            return

        # Valida el prefijo CIDR
        if not validar_prefijo(prefijo):
            print("\n Error: El prefijo debe estar entre 0 y 32")
            return

        prefijo = int(prefijo)

        # Convierte la IP a binario
        ip_bin = ip_a_bin(ip)

        # Genera la máscara en binario según el prefijo
        mascara_bin = '1' * prefijo + '0' * (32 - prefijo)

        # Calcula la dirección de red usando AND lógico
        network_bin = ''.join(
            '1' if ip_bin[i] == '1' and mascara_bin[i] == '1' else '0'
            for i in range(32)
        )

        # Calcula la dirección broadcast (bits de host en 1)
        broadcast_bin = network_bin[:prefijo] + '1' * (32 - prefijo)

        # Calcula el primer host válido
        primer_host_bin = network_bin[:-1] + '1'

        # Calcula el último host válido
        ultimo_host_bin = broadcast_bin[:-1] + '0'

        # Convierte los resultados binarios a decimal
        network = bin_a_ip(network_bin)
        broadcast = bin_a_ip(broadcast_bin)
        primer_host = bin_a_ip(primer_host_bin)
        ultimo_host = bin_a_ip(ultimo_host_bin)
        mascara = bin_a_ip(mascara_bin)

        # Calcula el número de hosts válidos
        # Para /31 y /32 no hay hosts utilizables
        hosts_validos = (2 ** (32 - prefijo)) - 2 if prefijo < 31 else 0

        # Muestra los resultados
        print("\n┌" + "─"*58 + "┐")
        print("│" + " RESULTADOS DEL CÁLCULO CIDR".center(58) + "│")
        print("├" + "─"*58 + "┤")
        print("│" + " "*58 + "│")

        print(f"│ {'Network:':<17} {network:<39}│")
        print(f"│ {'Broadcast:':<17} {broadcast:<39}│")
        print(f"│ {'Primer host:':<17} {primer_host:<39}│")
        print(f"│ {'Último host:':<17} {ultimo_host:<39}│")
        print(f"│ {'Máscara:':<17} {mascara:<39}│")
        print(f"│ {'Prefijo:':<17} /{prefijo:<38}│")
        print(f"│ {'Hosts válidos:':<17} {hosts_validos:<39}│")

        print("│" + " "*58 + "│")
        print("└" + "─"*58 + "┘")

        # Pregunta si se desea ver la representación binaria
        ver_binario = input(
            "\n ¿Deseas ver la representación binaria? (s/n): "
        ).strip().lower()

        if ver_binario == 's':
            print("\n┌" + "─"*58 + "┐")
            print("│" + " REPRESENTACIÓN BINARIA".center(58) + "│")
            print("├" + "─"*58 + "┤")

            # Da formato a las cadenas binarias por octetos
            bin_ip_str = (
                f"{ip_bin[:8]}.{ip_bin[8:16]}."
                f"{ip_bin[16:24]}.{ip_bin[24:32]}"
            )
            bin_mask_str = (
                f"{mascara_bin[:8]}.{mascara_bin[8:16]}."
                f"{mascara_bin[16:24]}.{mascara_bin[24:32]}"
            )
            bin_net_str = (
                f"{network_bin[:8]}.{network_bin[8:16]}."
                f"{network_bin[16:24]}.{network_bin[24:32]}"
            )
            bin_bcast_str = (
                f"{broadcast_bin[:8]}.{broadcast_bin[8:16]}."
                f"{broadcast_bin[16:24]}.{broadcast_bin[24:32]}"
            )

            print(f"│ {'IP entrada:':<13} {bin_ip_str:<43}│")
            print(f"│ {'Máscara:':<13} {bin_mask_str:<43}│")
            print(f"│ {'Network:':<13} {bin_net_str:<43}│")
            print(f"│ {'Broadcast:':<13} {bin_bcast_str:<43}│")
            print("└" + "─"*58 + "┘")

    except Exception as e:
        # Captura cualquier error inesperado
        print(f"\n Error inesperado: {e}")

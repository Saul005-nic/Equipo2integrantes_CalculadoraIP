# Calculadora IP - CIDR y VLSM

Proyecto 3 para la materia de Redes de Computadoras

**Instituto Politécnico Nacional**  
**Escuela Superior de Cómputo**

---

## Descripción

Este proyecto implementa dos herramientas para el cálculo y diseño de redes IP:

- **Calculadora CIDR**: Calcula dirección de red, broadcast, rango de hosts, máscara y hosts disponibles.
- **Calculadora VLSM**: Subdivide una red en múltiples subredes de tamaño variable optimizando el uso de direcciones.

---

## Requisitos del Sistema

- Python 3.6 o superior
- Sistema operativo: Windows, Linux o macOS
- Librerías: Solo librerías estándar de Python (no requiere instalación adicional)

---

## Instalación y Ejecución

### Paso 1: Verificar Python

Abre una terminal y verifica que Python esté instalado:

**Windows:**
```cmd
python --version
```

**Linux/macOS:**
```bash
python3 --version
```


## Paso 2: Ejecutar el Programa

**Opción A - Windows:**
```cmd
run.bat
```
O hacer doble clic en el archivo `run.bat`

**Opción B - Linux/macOS:**
```bash
chmod +x run.sh
./run.sh
```

**Opción C - Ejecución Directa:**
```bash
# Windows
python main.py

# Linux/macOS
python3 main.py
```

## Paso 3: Usar el Programa

1. Selecciona una opción del menú (1: CIDR, 2: VLSM, 3: Salir)
2. Sigue las instrucciones en pantalla
3. Ingresa los datos solicitados
4. Presiona ENTER para volver al menú



## Casos de Prueba

### Prueba 1: CIDR - Red Clase C

**Entrada:**
```
192.168.10.0/24
```

**Resultado esperado:**
```
Network:       192.168.10.0
Broadcast:     192.168.10.255
Primer host:   192.168.10.1
Último host:   192.168.10.254
Máscara:       255.255.255.0
Prefijo:       /24
Hosts válidos: 254
```

---

### Prueba 2: CIDR - Red Pequeña

**Entrada:**
```
10.0.0.0/30
```

**Resultado esperado:**
```
Network:       10.0.0.0
Broadcast:     10.0.0.3
Primer host:   10.0.0.1
Último host:   10.0.0.2
Máscara:       255.255.255.252
Hosts válidos: 2
```

---

### Prueba 3: VLSM - Subdivisión Básica

**Entrada:**
```
Red base: 192.168.0.0/24
Número de subredes: 4

Subred 1: Ventas, 100 hosts
Subred 2: Admin, 50 hosts
Subred 3: Juridico, 25 hosts
Subred 4: Gerencia, 10 hosts
```

**Resultado esperado:**
```
[1] Ventas
    Network:       192.168.0.0/25
    Hosts válidos: 126

[2] Admin
    Network:       192.168.0.128/26
    Hosts válidos: 62

[3] Juridico
    Network:       192.168.0.192/27
    Hosts válidos: 30

[4] Gerencia
    Network:       192.168.0.224/28
    Hosts válidos: 14
```

Verificar:
- Las subredes están ordenadas de mayor a menor
- No hay solapamiento entre subredes
- Cada subred tiene suficientes hosts

---

### Prueba 4: Validación - Prefijo Inválido

**Entrada:**
```
192.168.1.0/35
```

**Resultado esperado:**
```
Error: El prefijo debe estar entre 0 y 32
```

---

### Prueba 5: VLSM - Espacio Insuficiente

**Entrada:**
```
Red base: 192.168.0.0/30
Subred: Red, 10 hosts
```

**Resultado esperado:**
```
ERROR: No hay suficiente espacio en la red base
Espacio requerido: 16 direcciones
Espacio disponible: 4 direcciones
```

---


## Autores

- Illoldi Sanchez Oscar Gibran
- Salazar Cortes Saul Nicolas


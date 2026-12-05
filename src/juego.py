import random

# ==========================================
# 1. CAPA DE DATOS (Gestión de Estado)
# ==========================================
def crear_marcador():
    """Inicializa el diccionario que guarda los puntajes en memoria."""
    return {"usuario": 0, "cpu": 0, "empates": 0, "rondas": 0}


# ==========================================
# 2. CAPA DE LÓGICA DE NEGOCIO (Motor del Juego)
# ==========================================
def generar_jugada_cpu():
    """Genera un número aleatorio del 1 al 3 para la computadora."""
    return random.randint(1, 3)

def evaluar_ganador(usuario, cpu):
    """
    Aplica las reglas del negocio mediante condicionales.
    1 = Piedra, 2 = Papel, 3 = Tijera
    """
    if usuario == cpu:
        return "empate"
    elif (usuario == 1 and cpu == 3) or \
         (usuario == 3 and cpu == 2) or \
         (usuario == 2 and cpu == 1):
        return "usuario"
    else:
        return "cpu"

def actualizar_marcador(marcador, resultado):
    """Actualiza los contadores según el resultado de la ronda."""
    marcador["rondas"] += 1
    if resultado == "usuario":
        marcador["usuario"] += 1
    elif resultado == "cpu":
        marcador["cpu"] += 1
    else:
        marcador["empates"] += 1


# ==========================================
# 3. CAPA DE PRESENTACIÓN (Interfaz de Usuario)
# ==========================================
def mostrar_menu():
    print("\n==============================")
    print("   PIEDRA, PAPEL O TIJERA")
    print("==============================")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Salir y ver resumen")

def mostrar_resultado_ronda(opcion_usr, opcion_cpu, resultado, marcador):
    nombres = {1: "Piedra", 2: "Papel", 3: "Tijera"}
    print(f"\n🧑 Tú elegiste: {nombres[opcion_usr]}")
    print(f"🤖 CPU eligió:  {nombres[opcion_cpu]}")
    
    if resultado == "empate":
        print("🤝 Resultado: ¡Empate!")
    elif resultado == "usuario":
        print("🎉 Resultado: ¡Ganaste esta ronda!")
    else:
        print("💻 Resultado: Ganó la computadora.")
        
    print(f"📊 Marcador -> Tú: {marcador['usuario']} | CPU: {marcador['cpu']} | Empates: {marcador['empates']}")

def ejecutar_juego():
    """Controlador principal que une todas las capas."""
    marcador = crear_marcador()
    
    # Estructura repetitiva principal del juego
    while True:
        mostrar_menu()
        entrada = input("Selecciona tu jugada (1-4): ")
        
        if not entrada.isdigit():
            print("⚠️ Entrada inválida. Debes escribir un número.")
            continue
            
        opcion_usr = int(entrada)
        
        if opcion_usr == 4:
            print("\n🏁 PARTIDA FINALIZADA 🏁")
            print(f"Total de rondas jugadas: {marcador['rondas']}")
            print(f"Puntaje final -> Tú: {marcador['usuario']} | CPU: {marcador['cpu']} | Empates: {marcador['empates']}")
            break
            
        if opcion_usr not in (1, 2, 3):
            print("⚠️ Opción incorrecta. Elige entre 1 y 4.")
            continue
            
        # Ejecución de la lógica de la ronda
        opcion_cpu = generar_jugada_cpu()
        resultado = evaluar_ganador(opcion_usr, opcion_cpu)
        actualizar_marcador(marcador, resultado)
        mostrar_resultado_ronda(opcion_usr, opcion_cpu, resultado, marcador)

if __name__ == "__main__":
    ejecutar_juego()

# PIEDRA, PAPEL O TIJERA

def mostrar_menu():
    """Muestra las opciones disponibles al usuario."""
    print("\n--- PIEDRA, PAPEL O TIJERA ---")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Salir")

def iniciar_avance():
    """Bucle principal que captura y valida la entrada del jugador."""
    opciones = {1: "Piedra", 2: "Papel", 3: "Tijera"}
    
    while True:
        mostrar_menu()
        entrada = input("Elige una opción (1-4): ")
        
        # Validación de entrada numérica
        if not entrada.isdigit():
            print("⚠️ Error: Por favor ingresa un número válido.")
            continue
            
        opcion = int(entrada)
        
        if opcion == 4:
            print("Saliendo del programa... ¡Hasta luego!")
            break
        elif opcion in opciones:
            print(f"✅ Elegiste: {opciones[opcion]}")
            print("⏳ [En desarrollo: Aquí se generará la jugada de la CPU y se evaluará el ganador]")
        else:
            print("⚠️ Opción fuera de rango. Intenta de nuevo.")

if __name__ == "__main__":
    iniciar_avance()

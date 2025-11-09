"""
Conversor de Decimal a Binario (8 bits)
Convierte un número decimal de 2 cifras (0-99) a su representación binaria de 8 bits
"""

def decimal_a_binario_8bits(decimal):
    """
    Convierte un número decimal a binario de 8 bits usando el algoritmo de divisiones sucesivas.
    
    Algoritmo:
    1. Dividir el número decimal entre 2
    2. Guardar el residuo (0 o 1)
    3. Usar el cociente para la siguiente división
    4. Repetir hasta que el cociente sea 0
    5. Los residuos en orden inverso forman el número binario
    6. Rellenar con ceros a la izquierda hasta completar 8 bits
    
    Args:
        decimal (int): Número decimal de 2 cifras (10-99)
        
    Returns:
        str: Representación binaria de 8 bits
    """
    # Validar entrada
    if not isinstance(decimal, int):
        raise ValueError("El valor debe ser un número entero")
    
    if decimal < 10 or decimal > 99:
        raise ValueError("El número debe ser de 2 cifras (10-99)")
    
    # Lista para almacenar los residuos (bits)
    bits = []
    numero = decimal
    
    # Algoritmo de divisiones sucesivas
    print(f"\n--- Conversión de {decimal} a binario ---")
    print(f"{'Número':<10} {'÷ 2':<10} {'Cociente':<12} {'Residuo':<10}")
    print("-" * 45)
    
    while numero > 0:
        cociente = numero // 2
        residuo = numero % 2
        print(f"{numero:<10} ÷ 2 = {cociente:<12} Residuo: {residuo}")
        bits.append(str(residuo))
        numero = cociente
    
    # Invertir los bits (el primer residuo es el bit menos significativo)
    binario = ''.join(reversed(bits))
    
    # Rellenar con ceros a la izquierda hasta 8 bits
    binario_8bits = binario.zfill(8)
    
    print("-" * 45)
    print(f"Bits en orden inverso: {binario_8bits}")
    print(f"\nResultado: {decimal} (decimal) = {binario_8bits} (binario)")
    
    return binario_8bits


def verificar_conversion(decimal, binario):
    """
    Verifica que la conversión sea correcta convirtiendo el binario de vuelta a decimal.
    
    Args:
        decimal (int): Número decimal original
        binario (str): Número binario de 8 bits
        
    Returns:
        bool: True si la conversión es correcta
    """
    # Convertir binario a decimal para verificar
    decimal_verificado = int(binario, 2)
    
    print(f"\n--- Verificación ---")
    print(f"Binario: {binario}")
    print(f"Convertido a decimal: {decimal_verificado}")
    print(f"Original: {decimal}")
    print(f"¿Correcto? {'✓ Sí' if decimal == decimal_verificado else '✗ No'}")
    
    return decimal == decimal_verificado


def mostrar_menu():
    """Muestra el menú principal del programa."""
    print("\n" + "="*50)
    print("  CONVERSOR DECIMAL A BINARIO (8 bits)")
    print("="*50)
    print("\n1. Convertir un número")
    print("2. Convertir múltiples números")
    print("3. Salir")
    print("-"*50)


def main():
    """Función principal del programa."""
    while True:
        mostrar_menu()
        
        try:
            opcion = input("\nSeleccione una opción (1-3): ").strip()
            
            if opcion == "1":
                # Conversión de un solo número
                numero = int(input("\nIngrese un número decimal de 2 cifras (10-99): "))
                binario = decimal_a_binario_8bits(numero)
                verificar_conversion(numero, binario)
                
                input("\nPresione Enter para continuar...")
                
            elif opcion == "2":
                # Conversión de múltiples números
                print("\nIngrese números separados por comas (ej: 10,25,50,75)")
                entrada = input("Números: ")
                numeros = [int(n.strip()) for n in entrada.split(",")]
                
                print(f"\n{'Decimal':<10} {'Binario (8 bits)':<20}")
                print("-" * 30)
                
                for num in numeros:
                    binario = decimal_a_binario_8bits(num)
                    print(f"{num:<10} {binario:<20}")
                
                input("\nPresione Enter para continuar...")
                
            elif opcion == "3":
                print("\n¡Hasta luego!")
                break
                
            else:
                print("\n❌ Opción inválida. Intente nuevamente.")
                
        except ValueError as e:
            print(f"\n❌ Error: {e}")
            input("\nPresione Enter para continuar...")
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego!")
            break


if __name__ == "__main__":
    # Ejemplos de prueba automática
    print("\n" + "="*50)
    print("  EJEMPLOS DE CONVERSIÓN")
    print("="*50)
    
    ejemplos = [10, 15, 25, 42, 50, 75, 99]
    
    for num in ejemplos:
        try:
            binario = decimal_a_binario_8bits(num)
            verificar_conversion(num, binario)
        except ValueError as e:
            print(f"\n❌ Error con {num}: {e}")
        print("\n" + "-"*50)
    
    # Iniciar programa interactivo
    input("\nPresione Enter para iniciar el programa interactivo...")
    main()
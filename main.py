#!/usr/bin/env python3
"""
Parcial 1 de Computación Gráfica
Procesamiento de Imágenes: Combinación en Grid y Fusión con Marca de Agua

Este programa implementa las dos funciones requeridas en el parcial:

1. Función que recibe 4 imágenes y retorna como resultado una imagen en formato jpg
   con la unión de las 4 imágenes, separadas con un marco. El color del marco se
   debe ingresar a la función como parámetro.

2. Función que recibe 2 imágenes de diferente tamaño y retorna como resultado una
   imagen en formato jpg con la fusión de las 2 imágenes a partir del centro de la
   imagen más grande. La imagen más grande debe quedar con un efecto de marca de agua
   para que se resalte la imagen más pequeña.

Incluye una subrutina que muestra en pantalla el resultado de las dos funciones
como se especifica en las instrucciones.

Autor: Estudiante
Arquitectura: Clean Architecture con separación de capas
"""

import sys
from pathlib import Path

# Add the current directory to the Python path for imports
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

# Import the controller using absolute imports
from presentation.controllers.parcial_controller import ParcialController


def main():
    """
    Función principal que ejecuta la demostración del parcial.

    Como se especifica en las instrucciones:
    "Recuerde hacer una subrutina que muestre en pantalla el resultado de las dos funciones"
    """

    print("PARCIAL 1 DE COMPUTACIÓN GRÁFICA")
    print("Universidad Tecnológica de Pereira")
    print("=" * 60)
    print("Implementación de funciones de procesamiento de imágenes:")
    print("1. Combinación de 4 imágenes en grid 2x2 con marcos")
    print("2. Fusión de imágenes con efecto marca de agua")
    print("=" * 60)

    try:
        # Initialize the main controller
        controller = ParcialController()

        # Create test images if they don't exist
        controller.create_test_images_if_needed()

        # Run the complete demonstration
        controller.run_demonstration()

        # Mantener las ventanas abiertas
        print("\n⏳ Manteniendo ventanas abiertas...")
        print("   Presione Ctrl+C para salir del programa.")

        try:
            # Mantener el programa vivo para que las ventanas permanezcan abiertas
            import matplotlib.pyplot as plt

            plt.show(block=True)  # Bloquear hasta que se cierren las ventanas
        except KeyboardInterrupt:
            print("\n🔚 Cerrando programa...")

    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario.")
        sys.exit(0)

    except Exception as e:
        print(f"\nError inesperado: {e}")
        print("Por favor, verifique que todas las dependencias estén instaladas:")
        print("  - Pillow (PIL)")
        print("  - numpy")
        sys.exit(1)


def run_individual_exercise():
    """
    Función alternativa para ejecutar ejercicios individuales.
    Útil para pruebas específicas.
    """
    print("¿Qué ejercicio desea ejecutar?")
    print("1. Combinación de 4 imágenes en grid")
    print("2. Fusión con marca de agua")
    print("3. Ambos ejercicios (demostración completa)")

    try:
        choice = input("\nIngrese su opción (1-3): ").strip()
        controller = ParcialController()
        controller.create_test_images_if_needed()

        if choice == "1":
            controller.run_exercise_1()
        elif choice == "2":
            controller.run_exercise_2()
        elif choice == "3":
            controller.run_demonstration()
        else:
            print("Opción no válida. Ejecutando demostración completa...")
            controller.run_demonstration()

    except KeyboardInterrupt:
        print("\nOperación cancelada por el usuario.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    """
    Punto de entrada del programa.

    Ejecuta la demostración completa de ambas funciones como se requiere
    en las instrucciones del parcial.
    """

    # Check if running in interactive mode
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        run_individual_exercise()
    else:
        main()

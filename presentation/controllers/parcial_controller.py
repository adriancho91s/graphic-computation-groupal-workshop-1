"""
Presentation controller for the Computer Graphics Partial 1.
Handles user interaction and coordinates the execution of both exercises.
"""

from pathlib import Path
from typing import List

from domain.entities.image_data import GridConfiguration, WatermarkConfiguration
from domain.use_cases.image_operations import (
    GridCombinerUseCase,
    WatermarkFusionUseCase,
    ImageDisplayUseCase,
)
from infrastructure.adapters.image_processor import PillowImageProcessor
from infrastructure.adapters.display import ImageDisplayAdapter
from infrastructure.repositories.image_repository import FileSystemImageRepository


class ParcialController:
    """
    Main controller for the Computer Graphics Partial 1.

    Coordinates the execution of both exercises as specified in the PDF:
    1. Combine 4 images in a 2x2 grid with colored frames
    2. Fuse 2 images with watermark effect

    Includes the required subroutine to display results on screen.
    """

    def __init__(self):
        # Initialize infrastructure dependencies
        self.image_repository = FileSystemImageRepository()
        self.image_processor = PillowImageProcessor()
        self.display_adapter = ImageDisplayAdapter()

        # Initialize use cases
        self.grid_combiner = GridCombinerUseCase(
            self.image_repository, self.image_processor
        )
        self.watermark_fusion = WatermarkFusionUseCase(
            self.image_repository, self.image_processor
        )
        self.display_service = ImageDisplayUseCase(self.display_adapter)

    def run_exercise_1(self) -> None:
        """
        Exercise 1: Combine 4 images in a 2x2 grid with colored frames.

        Uses the specified images: top-left.jpg, top-right.jpg, bottom-left.jpg, bottom-right.jpg
        """
        print("=" * 60)
        print("EJERCICIO 1: COMBINACIÓN DE 4 IMÁGENES EN GRID 2x2")
        print("=" * 60)

        # Define image paths as specified
        image_paths = [
            Path("images/top-left.jpg"),
            Path("images/top-right.jpg"),
            Path("images/bottom-left.jpg"),
            Path("images/bottom-right.jpg"),
        ]

        # Verify all images exist
        missing_images = [
            path for path in image_paths if not self.image_repository.exists(path)
        ]
        if missing_images:
            print("ERROR: Las siguientes imágenes no se encontraron:")
            for path in missing_images:
                print(f"  - {path}")
            print(
                "\nPor favor, asegúrese de que todas las imágenes estén en el directorio 'images/'"
            )
            return

        # Configure the grid with a gray frame (as shown in the example)
        grid_config = GridConfiguration(
            frame_color=(128, 128, 128), frame_width=15  # Gray frame
        )

        # Define output path
        output_path = Path("results/exercise_1_grid_combination.jpg")
        output_path.parent.mkdir(exist_ok=True)

        print("Procesando las 4 imágenes...")
        print(f"  - Imagen superior izquierda: {image_paths[0]}")
        print(f"  - Imagen superior derecha: {image_paths[1]}")
        print(f"  - Imagen inferior izquierda: {image_paths[2]}")
        print(f"  - Imagen inferior derecha: {image_paths[3]}")
        print(f"  - Color del marco: RGB{grid_config.frame_color}")
        print(f"  - Ancho del marco: {grid_config.frame_width} píxeles")

        # Execute the grid combination
        result = self.grid_combiner.process(image_paths, grid_config, output_path)

        if result.success:
            print(f"\n✓ Grid combinado exitosamente: {result.output_path}")
            print("\nMostrando resultado en pantalla...")

            # Display the result with enhanced matplotlib visualization
            self.display_adapter.show_grid_result_with_originals(
                image_paths, result.output_path
            )
        else:
            print(f"\n✗ Error en la combinación: {result.error_message}")

    def run_exercise_2(self) -> None:
        """
        Exercise 2: Fuse 2 images with watermark effect.

        Uses the grid result from Exercise 1 as the large image base,
        and applies watermark effect with the small image on top.
        """
        print("\n" + "=" * 60)
        print("EJERCICIO 2: FUSIÓN CON EFECTO MARCA DE AGUA")
        print("=" * 60)

        # First, ensure we have the grid result from Exercise 1
        grid_result_path = Path("results/exercise_1_grid_combination.jpg")
        small_image_path = Path("images/small-img.jpg")

        # Define image paths using the grid result as the large image
        image_paths = [
            grid_result_path,  # Grid result as large image base
            small_image_path,  # Small image as specified in PDF
        ]

        # Verify images exist
        missing_images = [
            path for path in image_paths if not self.image_repository.exists(path)
        ]
        if missing_images:
            print("ERROR: Las siguientes imágenes no se encontraron:")
            for path in missing_images:
                print(f"  - {path}")

            # If grid result is missing, run Exercise 1 first
            if grid_result_path in missing_images:
                print(
                    "\n⚠️  El resultado del Ejercicio 1 no existe. Ejecutando Ejercicio 1 primero..."
                )
                self.run_exercise_1()
            else:
                print(
                    "\nPor favor, asegúrese de que las imágenes necesarias estén disponibles."
                )
                return

        # Configure the watermark effect to match PDF specification
        watermark_config = WatermarkConfiguration(
            opacity=0.3,
            brightness_factor=0.4,  # Much more faded as shown in PDF
            contrast_factor=0.6,  # Lower contrast for better watermark effect
            center_position=True,
            margin=20,
        )

        # Define output path
        output_path = Path("results/exercise_2_watermark_fusion.jpg")
        output_path.parent.mkdir(exist_ok=True)

        print("Procesando fusión con marca de agua...")
        print(f"  - Imagen base (grid combinado): {image_paths[0]}")
        print(f"  - Imagen pequeña a superponer: {image_paths[1]}")
        print(f"  - Opacidad de marca de agua: {watermark_config.opacity}")
        print(f"  - Factor de brillo: {watermark_config.brightness_factor}")
        print(f"  - Factor de contraste: {watermark_config.contrast_factor}")
        print("  - El grid de 4 imágenes se usará como fondo con efecto marca de agua")

        # Execute the watermark fusion
        result = self.watermark_fusion.process(
            image_paths[0], image_paths[1], watermark_config, output_path
        )

        if result.success:
            print(f"\n✓ Fusión completada exitosamente: {result.output_path}")
            print("\nMostrando resultado en pantalla...")

            # Display the result with enhanced matplotlib visualization
            self.display_adapter.show_watermark_result_with_originals(
                image_paths[0], image_paths[1], result.output_path
            )
        else:
            print(f"\n✗ Error en la fusión: {result.error_message}")

    def run_demonstration(self) -> None:
        """
        Subroutine to demonstrate both functions as required by the partial.

        "Recuerde hacer una subrutina que muestre en pantalla el resultado de las dos funciones"
        """
        print("PARCIAL 1 DE COMPUTACIÓN GRÁFICA")
        print("Procesamiento de Imágenes: Grid y Fusión con Marca de Agua")
        print("=" * 60)

        try:
            # Execute Exercise 1
            self.run_exercise_1()

            # Execute Exercise 2
            self.run_exercise_2()

            print("\n" + "=" * 60)
            print("DEMOSTRACIÓN COMPLETADA")
            print("=" * 60)
            print("✓ Ejercicio 1: Combinación de 4 imágenes en grid 2x2")
            print("✓ Ejercicio 2: Fusión con efecto marca de agua")
            print("\nLos resultados se han guardado en el directorio 'results/'")
            print("Las imágenes se han mostrado en pantalla como se requiere.")
            print("\n📋 NOTA: Las ventanas de matplotlib permanecerán abiertas.")
            print("💡 Cierre las ventanas manualmente o presione Ctrl+C para terminar.")

        except Exception as e:
            print(f"\n✗ Error durante la demostración: {e}")

    def create_test_images_if_needed(self) -> None:
        """Create test images if they don't exist."""
        required_images = [
            "images/top-left.jpg",
            "images/top-right.jpg",
            "images/bottom-left.jpg",
            "images/bottom-right.jpg",
            "images/small-img.jpg",  # As specified in PDF
        ]

        missing_any = any(not Path(img).exists() for img in required_images)

        if missing_any:
            print("Creando imágenes de muestra...")
            try:
                import subprocess

                subprocess.run(["python", "create_sample_images.py"], check=True)
                print("✓ Imágenes de muestra creadas exitosamente")
            except Exception as e:
                print(f"✗ Error creando imágenes de muestra: {e}")
                print("Por favor, ejecute 'python create_sample_images.py' manualmente")

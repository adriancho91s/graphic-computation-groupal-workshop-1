"""
Infrastructure adapter for displaying images using matplotlib.
Handles showing results to the user as required by the partial.
"""

import matplotlib

matplotlib.use("TkAgg")  # Backend interactivo para mantener ventanas abiertas
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np
from PIL import Image
from pathlib import Path
from typing import List

# Configurar matplotlib para mantener ventanas abiertas
plt.ion()  # Modo interactivo


class ImageDisplayAdapter:
    """
    Adapter for displaying images using matplotlib for proper visualization.

    As specified in the partial requirements:
    "Recuerde hacer una subrutina que muestre en pantalla el resultado de las dos funciones"

    Uses matplotlib as required by CLAUDE.md guidelines for all visual output.
    """

    def show_image(self, image_path: Path, title: str = "Resultado") -> bool:
        """
        Display an image on screen using matplotlib.

        Args:
            image_path: Path to the image file to display
            title: Title for the display window

        Returns:
            bool: True if successfully displayed, False otherwise
        """
        try:
            # Load image using PIL and convert to numpy array for matplotlib
            image = Image.open(image_path)
            img_array = np.array(image)

            # Create matplotlib figure
            plt.figure(figsize=(10, 8))
            plt.imshow(img_array)
            plt.title(title, fontsize=16, fontweight="bold")
            plt.axis("off")  # Hide axes for cleaner display

            # Add image info as subtitle
            height, width = img_array.shape[:2]
            plt.figtext(
                0.5,
                0.02,
                f"Dimensiones: {width}x{height} píxeles | Archivo: {image_path.name}",
                ha="center",
                fontsize=10,
                style="italic",
            )

            plt.tight_layout()
            plt.show()  # Mantener ventanas abiertas
            return True

        except Exception as e:
            print(f"Error displaying image {image_path}: {e}")
            return False

    def show_images_comparison(
        self, original_paths: List[Path], result_path: Path
    ) -> bool:
        """
        Show a comparison of original images and the result using matplotlib subplots.

        Args:
            original_paths: List of paths to original images
            result_path: Path to the processed result image

        Returns:
            bool: True if all images were displayed successfully
        """
        try:
            # Calculate grid layout based on number of images
            total_images = len(original_paths) + 1  # +1 for result
            cols = min(3, total_images)  # Max 3 columns
            rows = (total_images + cols - 1) // cols  # Ceiling division

            fig, axes = plt.subplots(rows, cols, figsize=(15, 5 * rows))
            fig.suptitle(
                "Comparación: Imágenes Originales vs Resultado",
                fontsize=16,
                fontweight="bold",
            )

            # Flatten axes for easier indexing
            if total_images == 1:
                axes = [axes]
            elif rows == 1:
                axes = axes if hasattr(axes, "__iter__") else [axes]
            else:
                axes = axes.flatten()

            # Display original images
            for i, path in enumerate(original_paths):
                image = Image.open(path)
                img_array = np.array(image)

                axes[i].imshow(img_array)
                axes[i].set_title(f"Original {i+1}\n{path.name}", fontsize=12)
                axes[i].axis("off")

            # Display result image
            result_image = Image.open(result_path)
            result_array = np.array(result_image)

            axes[len(original_paths)].imshow(result_array)
            axes[len(original_paths)].set_title(
                f"Resultado Final\n{result_path.name}",
                fontsize=12,
                fontweight="bold",
                color="red",
            )
            axes[len(original_paths)].axis("off")

            # Hide any unused subplots
            for i in range(total_images, len(axes)):
                axes[i].axis("off")

            plt.tight_layout()
            plt.show()  # Mantener ventanas abiertas
            return True

        except Exception as e:
            print(f"Error displaying image comparison: {e}")
            return False

    def show_grid_result_with_originals(
        self, original_paths: List[Path], result_path: Path
    ) -> bool:
        """
        Show a specialized comparison for grid combination exercise.

        Args:
            original_paths: List of 4 original image paths
            result_path: Path to the grid result image

        Returns:
            bool: True if successfully displayed
        """
        try:
            fig = plt.figure(figsize=(16, 10))

            # Show the 4 original images in a 2x2 grid
            for i, path in enumerate(original_paths[:4]):
                image = Image.open(path)
                img_array = np.array(image)

                plt.subplot(2, 2, i + 1)
                plt.imshow(img_array)
                plt.title(f"Imagen {i+1}\n{path.name}", fontsize=10)
                plt.axis("off")

            plt.suptitle(
                "Ejercicio 1: Combinación de 4 Imágenes en Grid",
                fontsize=16,
                fontweight="bold",
            )
            plt.tight_layout()
            plt.show()  # Mantener ventanas abiertas
            return True

        except Exception as e:
            print(f"Error displaying grid comparison: {e}")
            return False

    def show_watermark_result_with_originals(
        self, large_path: Path, small_path: Path, result_path: Path
    ) -> bool:
        """
        Show a specialized comparison for watermark fusion exercise.
        Now shows the grid combination as the large image base.

        Args:
            large_path: Path to the large image (grid result)
            small_path: Path to the small image
            result_path: Path to the fusion result

        Returns:
            bool: True if successfully displayed
        """
        try:
            fig, axes = plt.subplots(1, 3, figsize=(20, 8))

            # Show grid result as large image
            large_image = Image.open(large_path)
            large_array = np.array(large_image)
            axes[0].imshow(large_array)
            axes[0].set_title(
                f"Grid Base (Ejercicio 1)\n{large_path.name}", fontsize=12
            )
            axes[0].axis("off")

            # Show small image
            small_image = Image.open(small_path)
            small_array = np.array(small_image)
            axes[1].imshow(small_array)
            axes[1].set_title(f"Imagen Pequeña\n{small_path.name}", fontsize=12)
            axes[1].axis("off")

            # Show result
            result_image = Image.open(result_path)
            result_array = np.array(result_image)
            axes[2].imshow(result_array)
            axes[2].set_title(
                "RESULTADO: Grid + Marca de Agua", fontsize=12, fontweight="bold"
            )
            axes[2].axis("off")

            plt.suptitle(
                "Ejercicio 2: Fusión del Grid con Efecto Marca de Agua",
                fontsize=16,
                fontweight="bold",
            )
            plt.tight_layout()
            plt.show()  # Mantener ventanas abiertas
            return True

        except Exception as e:
            print(f"Error displaying watermark comparison: {e}")
            return False

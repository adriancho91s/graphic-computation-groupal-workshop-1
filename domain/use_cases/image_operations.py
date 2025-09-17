"""
Domain use cases for image processing operations.
Contains the business logic for the two main exercises from the partial.
"""

from abc import ABC, abstractmethod
from typing import List, Tuple
from pathlib import Path

from domain.entities.image_data import (
    ImageInfo,
    GridConfiguration,
    WatermarkConfiguration,
    ProcessingResult,
)


class ImageProcessor(ABC):
    """Abstract base class for image processing operations."""

    @abstractmethod
    def process(self, *args, **kwargs) -> ProcessingResult:
        """Process images according to specific logic."""
        pass


class GridCombinerUseCase(ImageProcessor):
    """
    Use case for Exercise 1: Combine 4 images in a 2x2 grid with frames.

    Business Logic:
    - Receives 4 image paths and frame configuration
    - Validates that all images exist and can be processed
    - Standardizes image sizes for uniform grid
    - Creates a 2x2 grid with colored frames
    - Returns the combined image
    """

    def __init__(self, image_repository, image_processor_adapter):
        self.image_repository = image_repository
        self.image_processor = image_processor_adapter

    def process(
        self, image_paths: List[Path], config: GridConfiguration, output_path: Path
    ) -> ProcessingResult:
        """
        Combines 4 images in a 2x2 grid with colored frames.

        Args:
            image_paths: List of 4 image file paths [top-left, top-right, bottom-left, bottom-right]
            config: Grid configuration with frame color and width
            output_path: Path where to save the result

        Returns:
            ProcessingResult indicating success or failure
        """
        try:
            # Validate input
            if len(image_paths) != 4:
                return ProcessingResult.error_result("Exactly 4 images are required")

            # Load and validate all images
            images_info = []
            for path in image_paths:
                if not self.image_repository.exists(path):
                    return ProcessingResult.error_result(f"Image not found: {path}")

                image_info = self.image_repository.get_image_info(path)
                images_info.append(image_info)

            # Calculate standardized size (minimum dimensions)
            min_width = min(img.width for img in images_info)
            min_height = min(img.height for img in images_info)
            standard_size = (min_width, min_height)

            # Calculate final grid dimensions
            grid_width = 2 * min_width + 3 * config.frame_width
            grid_height = 2 * min_height + 3 * config.frame_width

            # Process the grid combination
            result = self.image_processor.combine_images_in_grid(
                image_paths=image_paths,
                grid_size=(2, 2),
                image_size=standard_size,
                frame_color=config.frame_color,
                frame_width=config.frame_width,
                output_size=(grid_width, grid_height),
                output_path=output_path,
            )

            return ProcessingResult.success_result(output_path)

        except Exception as e:
            return ProcessingResult.error_result(f"Grid combination failed: {str(e)}")


class WatermarkFusionUseCase(ImageProcessor):
    """
    Use case for Exercise 2: Fuse two images with watermark effect.

    Business Logic:
    - Receives 2 image paths of different sizes
    - Determines which image is larger (base image)
    - Applies watermark effect to the larger image
    - Centers the smaller image on top of the watermarked base
    - Returns the fused image
    """

    def __init__(self, image_repository, image_processor_adapter):
        self.image_repository = image_repository
        self.image_processor = image_processor_adapter

    def process(
        self,
        image_path_1: Path,
        image_path_2: Path,
        config: WatermarkConfiguration,
        output_path: Path,
    ) -> ProcessingResult:
        """
        Fuses two images with watermark effect on the larger image.

        Args:
            image_path_1: Path to first image
            image_path_2: Path to second image
            config: Watermark configuration
            output_path: Path where to save the result

        Returns:
            ProcessingResult indicating success or failure
        """
        try:
            # Validate images exist
            if not self.image_repository.exists(image_path_1):
                return ProcessingResult.error_result(f"Image not found: {image_path_1}")

            if not self.image_repository.exists(image_path_2):
                return ProcessingResult.error_result(f"Image not found: {image_path_2}")

            # Get image information
            img1_info = self.image_repository.get_image_info(image_path_1)
            img2_info = self.image_repository.get_image_info(image_path_2)

            # Determine which image is larger (by area)
            if img1_info.area >= img2_info.area:
                large_image_path = image_path_1
                small_image_path = image_path_2
                large_image_info = img1_info
                small_image_info = img2_info
            else:
                large_image_path = image_path_2
                small_image_path = image_path_1
                large_image_info = img2_info
                small_image_info = img1_info

            # Calculate center position for small image
            center_x = (large_image_info.width - small_image_info.width) // 2
            center_y = (large_image_info.height - small_image_info.height) // 2

            # Ensure small image fits within large image boundaries
            if center_x < 0 or center_y < 0:
                # Need to resize small image to fit
                max_width = large_image_info.width - 2 * config.margin
                max_height = large_image_info.height - 2 * config.margin

                if max_width <= 0 or max_height <= 0:
                    return ProcessingResult.error_result(
                        "Images are incompatible for fusion"
                    )

            # Process the watermark fusion
            result = self.image_processor.fuse_with_watermark(
                large_image_path=large_image_path,
                small_image_path=small_image_path,
                large_image_size=large_image_info.size,
                small_image_size=small_image_info.size,
                watermark_config=config,
                output_path=output_path,
            )

            return ProcessingResult.success_result(output_path)

        except Exception as e:
            return ProcessingResult.error_result(f"Watermark fusion failed: {str(e)}")


class ImageDisplayUseCase:
    """
    Use case for displaying processed images to the user.
    As required by the partial instructions.
    """

    def __init__(self, display_adapter):
        self.display_adapter = display_adapter

    def show_result(self, image_path: Path, title: str = "Resultado") -> bool:
        """
        Shows the processed image on screen.

        Args:
            image_path: Path to the image to display
            title: Window title for the display

        Returns:
            bool: True if successfully displayed, False otherwise
        """
        try:
            return self.display_adapter.show_image(image_path, title)
        except Exception as e:
            print(f"Error displaying image: {e}")
            return False
